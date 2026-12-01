# Design Patterns Practice Tasks (C#, xUnit): New Stories

---

## Task 1: Performance Review Scorer (Strategy)

**Pattern:** Strategy · **Difficulty:** Medium

### Story
A company scores each employee on four monthly performance reviews. Each review is out of 10 points. An employee can **miss** a review. A missed review is either:
- **Excused** (approved leave): the employee receives the average of the reviews they attended.
- **Unexcused:** the employee receives 0 for that review.

After missed reviews are handled, the manager picks a **scoring policy** to turn the four review scores into one final score.

### Requirements
1. An employee's record has four slots. Each slot holds either a score (0–10) or a missed review (excused or unexcused).
2. A score outside 0–10 must throw `ArgumentOutOfRangeException`.
3. **Missed-review handling (done before aggregation):**
   - An excused miss becomes the average of the scores the employee attended.
   - An unexcused miss becomes 0.
   - If the employee attended no reviews, every excused miss becomes **0**.
4. **Three scoring policies**, each its own class:
   - `AverageAll`: average of all four scores.
   - `BestThree`: average of the three highest scores.
   - `BestOfEachHalf`: higher of reviews 1–2, plus higher of reviews 3–4, divided by 2.
5. The scorer accepts a policy and lets the manager change it.
6. Adding a new policy (for example `Median`) must **not** require editing the scorer.

### Required design
| Class / interface | Responsibility |
|---|---|
| `IScoringPolicy` | `double Score(double[] scores)` |
| `AverageAllPolicy`, `BestThreePolicy`, `BestOfEachHalfPolicy` | One policy each |
| `PerformanceScorer` | Handles missed reviews, then calls the chosen policy |

### Expected results

| Scores after missed-review handling | AverageAll | BestThree | BestOfEachHalf |
|---|---|---|---|
| `[8, 7, 6, 10]` | 7.75 | 8.33 | 9.00 |
| `[8, 8, 6, 10]` (review 2 excused) | 8.00 | 8.67 | 9.00 |
| `[8, 0, 6, 10]` (review 2 unexcused) | 6.00 | 8.00 | 9.00 |
| `[0, 0, 0, 0]` (missed all, unexcused) | 0.00 | 0.00 | 0.00 |

Employee who attended no reviews (all excused): **final score = 0.00** for every policy.

### Edge cases
- Excused miss with one attended review: the average is that one score.
- A score of exactly 0 is valid and counts as attended.
- A score of 10.5 or -1 must be rejected.
- Changing the policy changes the result for the same record, without rebuilding the record.

### Tests to pass
- `AverageAll_ReturnsMeanOfFourScores`
- `BestThree_ReturnsMeanOfHighestThree`
- `BestOfEachHalf_UsesHigherOfEachPair`
- `ExcusedMiss_UsesAverageOfAttendedReviews`
- `UnexcusedMiss_CountsAsZero`
- `AllExcusedMisses_ReturnZero`
- `ScoreAboveTen_Throws`
- `ChangingPolicy_ChangesResult_WithoutChangingRecord`

### Stretch goal
Add a `MedianPolicy`. Then show that `PerformanceScorer` was not edited.

---

## Task 2: Cinema Ticket Pricer (Strategy)

**Pattern:** Strategy · **Difficulty:** Medium

### Story
A cinema sells tickets under three pricing schemes. Each scheme calculates the **total price for the booking**. Amounts are in taka (৳).

| Scheme | Rule |
|---|---|
| Regular | Price × tickets. If the booking has **5 or more** tickets, 10% off the whole total. |
| Student | Price × tickets, with 30% off (total × 0.7). No group discount. |
| Early booking | If the show is **7 or more days away**: 20% off (total × 0.8). Otherwise: price × tickets + a ৳50 booking fee. |

### Requirements
1. Define `IPricingScheme` with `double CalculateTotal(double ticketPrice, int tickets, int daysBeforeShow)`.
2. Implement `RegularPricing`, `StudentPricing`, and `EarlyBookingPricing`.
3. Implement `BookingCalculator`, which holds one scheme and can change it with `SetScheme(...)` while the program runs.
4. A booking of **exactly 5** tickets gets the Regular group discount. A booking of **exactly 4** does not.
5. A show exactly **7 days** away gets the Early booking discount.
6. A ticket price or ticket count below the minimum must throw `ArgumentOutOfRangeException`. Tickets must be at least 1.

### Required design
| Class | Responsibility |
|---|---|
| `IPricingScheme` | The shared rule |
| `RegularPricing`, `StudentPricing`, `EarlyBookingPricing` | One scheme each |
| `BookingCalculator` | Holds a scheme, calls it, changes it with `SetScheme` |

### Expected results

**Example 1** (ticket ৳300, 2 tickets, show in 3 days)

| Scheme | Total |
|---|---|
| Regular | 600 |
| Student | 420 |
| Early booking | 650 |

**Example 2** (ticket ৳300, 6 tickets, show in 10 days)

| Scheme | Total |
|---|---|
| Regular | 1620 |
| Student | 1260 |
| Early booking | 1440 |

### Edge cases
- Exactly 5 tickets: Regular gets 10% off. Exactly 4: no discount.
- Exactly 7 days before the show: Early booking discount applies.
- 6 days before the show: the ৳50 booking fee applies instead.
- Zero tickets or a negative ticket price must throw.

### Tests to pass
- `Regular_NoGroupDiscountAtFourTickets`
- `Regular_GroupDiscountAtFiveTickets`
- `Student_Takes30PercentOff`
- `EarlyBooking_DiscountAtSevenDays`
- `EarlyBooking_AddsFeeAtSixDays`
- `Calculator_SwitchingScheme_ChangesTotal`
- `ZeroTickets_Throws`

### Stretch goal
Add a `VoucherPricing` scheme that makes the total free, without changing the three existing schemes. (Hint: a wrapper class that also implements `IPricingScheme`.)

---

## Task 3: Payment Method Factory (Simple Factory)

**Pattern:** Simple Factory (builds on Task 2) · **Difficulty:** Easy to medium

### Story
A customer chooses how to pay on a checkout page, so the choice arrives as text such as `"card"`. The checkout code must not contain `if` chains that build payment objects.

Each payment method adds a **fee** to the amount:
- **Cash:** no fee.
- **Card:** 2% of the amount.
- **Wallet:** a flat ৳10.

### Requirements
1. Define `IPaymentMethod` with `double CalculateFee(double amount)`.
2. Implement `CashPayment`, `CardPayment`, and `WalletPayment`.
3. Create `PaymentMethodFactory` with `static IPaymentMethod Create(string name)`.
4. Names are **case-insensitive**: `"Card"`, `"CARD"`, and `"card"` all return `CardPayment`.
5. Surrounding spaces are ignored: `"  cash "` returns `CashPayment`.
6. An unknown name throws `ArgumentException` with the name in the message.
7. A null or empty name throws `ArgumentException`.
8. `CheckoutService` receives a method name and never calls `new` on a payment class. Its `Total(name, amount)` returns amount + fee.
9. Adding `"bank transfer"` later must require changes **only** to the factory and a new class.

### Required design
| Class | Responsibility |
|---|---|
| `PaymentMethodFactory` | Turns a name into an `IPaymentMethod` |
| `CheckoutService` | Takes a name and amount, asks the factory, returns the total |

### Expected results

| Call | Result |
|---|---|
| `Total("cash", 1000)` | 1000 |
| `Total("card", 1000)` | 1020 |
| `Total("wallet", 1000)` | 1010 |
| `Total("  CARD ", 500)` | 510 |
| `Create("crypto")` | throws `ArgumentException` |
| `Create("")` or `Create(null)` | throws `ArgumentException` |

### Edge cases
- The returned type is the interface `IPaymentMethod`, not the concrete class.
- Two calls to `Create("card")` return two different objects.
- An amount of 0 gives a fee of 0 for every method.

### Tests to pass
- `Create_IsCaseInsensitive`
- `Create_IgnoresSurroundingSpaces`
- `Create_UnknownName_Throws`
- `Create_NullOrEmpty_Throws`
- `Checkout_Card_AddsTwoPercentFee`
- `Checkout_Cash_AddsNoFee`

### Stretch goal
Add `"bank transfer"` (flat ৳25 fee). Show that `CheckoutService` did not change.

---

## Task 4: Restaurant Bill Generator (Template Method)

**Pattern:** Template Method · **Difficulty:** Medium

### Story
A restaurant prints each customer's bill as **plain text**, **HTML**, or **Markdown**. Every format follows the same steps: header, one line per ordered item, footer with the total, then save. The order of steps never changes. Only the text of each step changes.

### Requirements
1. Each bill item has a name (text), a quantity (whole number ≥ 0), and a unit price (whole number ≥ 0). Line total = quantity × unit price.
2. The abstract base class `BillBuilder` owns the fixed sequence:
   1. Validate the item list (must not be null or empty)
   2. Write the header
   3. Write one line per item, in the order given
   4. Write the footer, including the total
   5. Save to the file name given
3. Subclasses supply only `BuildHeader()`, `BuildRow(BillItem)`, and `BuildFooter(int total)`.
4. A subclass must **not** be able to change the order of the steps.
5. HTML must escape the item name. `<b>Burger</b>` appears as `&lt;b&gt;Burger&lt;/b&gt;`.
6. Markdown must escape `|` in item names as `\|`.
7. Saving writes the **same** text the builder returns. Test this with the returned string.

### Required design
| Class | Responsibility |
|---|---|
| `BillBuilder` (abstract) | Fixed sequence, validation, total |
| `PlainTextBill`, `HtmlBill`, `MarkdownBill` | The three varying steps |

### Expected results

**Input:** `Burger`, quantity 2, unit price 180; `Juice`, quantity 3, unit price 60.

**Plain text** (`PlainTextBill`):
```
BILL
Burger x2 = 360
Juice x3 = 180
TOTAL = 540
```

**HTML** (`HtmlBill`):
```
<h1>Bill</h1>
<p>Burger x2 = 360</p>
<p>Juice x3 = 180</p>
<p>TOTAL = 540</p>
```

**Escaping test:** item `<b>Burger</b>` in HTML produces `&lt;b&gt;Burger&lt;/b&gt; x2 = 360`.

### Edge cases
- Empty item list: throws `ArgumentException`, and no file is written.
- Quantity 0: the line shows `x0 = 0`.
- Negative price: throws.
- The same item list passed to two builders gives two outputs and does not change the list.

### Tests to pass
- `PlainText_MatchesExpectedOutput`
- `Html_MatchesExpectedOutput`
- `Html_EscapesItemName`
- `Markdown_EscapesPipeCharacter`
- `EmptyList_Throws`
- `NegativePrice_Throws`
- `Build_CallsStepsInFixedOrder` (use a test subclass that records each call)

### Stretch goal
Add `CsvBill` using the same `Build` method, with **no changes to `BillBuilder`**. Wrap item names containing commas or quotes in `"`, and double any `"` inside them.

---

## Task 5: Music Library (Composite)

**Pattern:** Composite · **Difficulty:** Medium to hard

### Story
A music app organises songs into **playlists**. A playlist can contain songs and other playlists, to any depth. The app needs the total duration, the number of songs, and a printed tree.

### Requirements
1. Define `IMusicItem` with:
   - `int TotalDuration()` (seconds)
   - `int CountSongs()`
   - `void Print(int depth)`
2. `Song` is a leaf with a title and a duration in seconds.
3. `Playlist` is a composite with a name and a list of `IMusicItem` children.
4. `Playlist.Add(IMusicItem child)`:
   - Throws `ArgumentNullException` for null.
   - Throws `InvalidOperationException` if the child is the playlist itself, or if adding it would create a loop (a playlist containing one of its ancestors).
5. `Print` indents each level by **2 spaces**. Playlists are prefixed with `+ `, songs with `- `.
6. An empty playlist has total duration 0 and count 0.

### Required design
| Class | Responsibility |
|---|---|
| `IMusicItem` | Shared operations |
| `Song` | Leaf |
| `Playlist` | Composite: sums and prints its children |

### Expected results

Build this library:
```
Library
  Rock
    Thunder (200)
    Echo (180)
    Acoustic
      Silence (150)
  Jazz
    Blue Note (240)
```

| Query | Result |
|---|---|
| `Library.TotalDuration()` | 770 |
| `Library.CountSongs()` | 4 |
| `Rock.TotalDuration()` | 530 |
| `Rock.CountSongs()` | 3 |
| `Acoustic.TotalDuration()` | 150 |

Printed output of `Library.Print(0)`:
```
+ Library
  + Rock
    - Thunder
    - Echo
    + Acoustic
      - Silence
  + Jazz
    - Blue Note
```

Songs print only their title. Durations are used for totals, not printed.

### Edge cases
- Adding `Library` into `Acoustic` throws `InvalidOperationException`.
- Adding a playlist into itself throws.
- An empty `Acoustic` has total 0, count 0, and prints only its name.
- A tree four levels deep still gives correct totals.

### Tests to pass
- `Library_TotalDuration_SumsAllLevels`
- `Library_CountSongs_CountsLeavesOnly`
- `EmptyPlaylist_HasZeroTotals`
- `AddingAncestor_Throws`
- `AddingSelf_Throws`
- `Print_IndentsByTwoSpacesPerLevel`

### Stretch goal
Add `FindSong(string title)`. It returns the `Song` or `null`, and searches every level without a separate loop per level.

---

## Task 6: Gift Hamper Delivery (All four patterns)

**Patterns:** Composite, Strategy, Simple Factory, Template Method · **Difficulty:** Hard (lab-style)

### Story
A gift shop delivers **hampers**. A hamper can contain **items** and **gift boxes**. Gift boxes can contain items and other gift boxes. Each hamper has a delivery rate (Economy, Express, or Insured) chosen by name. Every hamper is delivered with the same workflow, except for packing and dispatch, which depend on whether it goes to a home address or to a courier partner.

### Requirements

**Composite**
1. An `Item` has a name, a weight in kg, and a declared value.
2. A `GiftBox` has a packaging weight and can contain items and other gift boxes.
3. `TotalWeightKg()` = packaging + every child's weight, recursively.
4. `TotalValue()` = sum of every child's declared value, recursively.

**Strategy**
5. `IDeliveryRate` has `double Quote(IHamper hamper, double distanceKm)`.
6. Three rates:
   - Economy: 50 + weight × 15 + distance × 2
   - Express: 120 + weight × 25 + distance × 4
   - Insured: 80 + weight × 20 + distance × 3 + declared value × 0.01
7. `DeliveryCalculator` holds a rate and can switch to another.

**Simple Factory**
8. `DeliveryRateFactory.Create(string name)` returns the rate. Names are case-insensitive. Unknown names throw.

**Template Method**
9. `DeliveryWorkflow.Run(IHamper hamper)` runs these steps in a fixed order:
   1. Validate (hamper not null; weight > 0)
   2. Reserve stock (base: prints `Reserve items`)
   3. Pack (abstract)
   4. Print label (abstract)
   5. Dispatch (abstract)
   6. Notify customer (virtual; default prints `Send status notification`)
10. `HomeDeliveryWorkflow` packs in standard wrapping, prints label `HOME`, and dispatches with a local courier.
11. `CourierPartnerWorkflow` packs in tamper-proof packaging, prints label `TRACKED`, books a partner courier, and overrides notify to send a tracking link.

### Expected results

**Hamper:** a hamper (packaging 0.4 kg) containing:
- A gift box (packaging 0.1 kg) holding Perfume (0.3 kg, value 2000) and Candle (0.1 kg, value 400)
- Cookie tin (0.5 kg, value 100)

| Query | Result |
|---|---|
| Total weight | **1.4** kg |
| Total value | **2500** |
| Economy at 10 km | **91** |
| Express at 10 km | **195** |
| Insured at 10 km | **163** |

Check: Express = 120 + 1.4 × 25 + 10 × 4 = 120 + 35 + 40 = 195.

### Edge cases
- An empty gift box has weight equal to its packaging and value 0.
- A gift box inside itself must be rejected.
- An unknown rate name throws at the factory.
- Switching the rate between two quotes gives different results, and the hamper is not changed.
- A new rate (for example `"Drone"`) must not require editing `DeliveryCalculator` or any existing rate class.

### Tests to pass
- `Hamper_TotalWeight_Is1Point4`
- `Hamper_TotalValue_Is2500`
- `Economy_At10Km_Is91`
- `Express_At10Km_Is195`
- `Insured_At10Km_Is163`
- `Factory_UnknownRate_Throws`
- `HomeDelivery_RunsStepsInOrder`
- `CourierPartner_OverridesOnlyNotify`
- `Calculator_SwitchingRate_ChangesQuote`

### Stretch goal
Add a `PremiumDelivery` rate that charges 5% of declared value above 2000, and a fragile-items workflow with an optional inspection hook. Change no existing class to do this.
