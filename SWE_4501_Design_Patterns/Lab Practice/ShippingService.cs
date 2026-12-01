using System;

interface IShippingStrategy
{
    double priceCalc(double orderprice, double itemweight, double distance);
}

class StandardShipping : IShippingStrategy
{
    public double priceCalc(double orderprice, double itemweight, double distance)
    {
        if(orderprice > 500)
        {
            return 0.0;
        }
        else
        {
            return 50.0 + (10.0 * itemweight); 
        }
    }
}

class ExpressShipping : IShippingStrategy
{
    public double priceCalc(double orderprice, double itemweight, double distance)
    {
        return 100.0 + (20.0 * itemweight); 
        
    }
}

class OvernightShipping : IShippingStrategy
{
    public double priceCalc(double orderprice, double itemweight, double distance)
    {
        if(distance > 5)
        {
            return 300.0 + (15.0 * itemweight) + (distance - 5) * 5;
        }
        else
        {
            return 300.0 + (15.0 * itemweight);
        }
        
    }
}

class ShippingService
{
    private IShippingStrategy strategy; 
    public ShippingService(IShippingStrategy strategy)
    {
        SetStrategy(strategy);
    }

    public void SetStrategy(IShippingStrategy strategy)
    {
        if (strategy == null)
        {
            throw new ArgumentNullException("strategy");
        }
        this.strategy = strategy;
    }

    public double priceCalc(double orderprice, double itemweight, double distance)
    {
        return strategy.priceCalc(orderprice,itemweight,distance);
    }
}

class Program                     
{
    static void Main()           
    {
        ShippingService s = new ShippingService(new StandardShipping());
        Console.WriteLine(s.priceCalc(450, 3, 0));
        s.SetStrategy(new OvernightShipping());
        Console.WriteLine(s.priceCalc(450, 3, 0));
    }

}