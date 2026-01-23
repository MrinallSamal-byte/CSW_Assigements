"""
Assignment 3 - Question 4
WriteaPythonfunctionthatcanacceptanynumberofsalesamountsaspositional L1,L2 arguments(*args)andadditionalinformation(suchasthenameofthesalesperson, date,andlocation)askeywordarguments(**kwargs).Thefunctionshouldperform thefollowingtasks: • Addupallthesalesamountsprovidedthrough*args. • Count and display how many pieces of extra information were provided through**kwargs. ExampleOutput: Total Sales Amount: 12500 Number of Extra Information Items: 3 Extra Information Provided: Name: John Doe Date: 2025-11-01 Location: Bhubaneswar 2Q5. CreateaPythondecoratorcalledtimerthathelpsmeasurehowlongafunctiontakes L2,L3 torun. • Adecoratorisaspecialtoolthatwrapsaroundafunctiontoaddextrafeatures withoutchangingtheoriginalfunction’scode. • Thetimerdecoratorshouldworkwithanyfunction,regardlessofthenumber ofinputarguments. • Whenafunctionwiththisdecoratoriscalled,itshould: – Recordthetimebeforethefunctionstarts. – Executetheoriginalfunction. – Recordthetimeafteritfinishes. – Calculateandprinthowmanysecondsthefunctiontooktorun. • Todemonstrateitsfunctionality,writeasimplefunctionthatwaitsforarandom duration(between0.5and1.5seconds),decorateitwith@timer,andthencall it. • Theprogramshouldprintboththesleepdurationandthetotaltimetakenfor thefunctiontoexecute.
"""

# Solution for Question 4

def calculate_sales(*args, **kwargs):
    """
    Calculate total sales and display extra information.
    
    Args:
        *args: Variable number of sales amounts
        **kwargs: Additional information as keyword arguments
    """
    # Add up all sales amounts
    total_sales = sum(args)
    
    # Count extra information items
    extra_info_count = len(kwargs)
    
    # Display results
    print("\n" + "="*60)
    print("SALES SUMMARY")
    print("="*60)
    print(f"Total Sales Amount: {total_sales}")
    print(f"Number of Extra Information Items: {extra_info_count}")
    
    if kwargs:
        print("\nExtra Information Provided:")
        for key, value in kwargs.items():
            print(f"  {key}: {value}")

def main():
    """Main function for Question 4"""
    print("Sales Calculation with *args and **kwargs")
    print("="*60)
    
    # Example 1: Basic usage
    print("\nExample 1: Basic sales calculation")
    calculate_sales(2500, 3000, 4000, 3000,
                    Name="John Doe",
                    Date="2025-11-01",
                    Location="Bhubaneswar")
    
    # Example 2: Different scenario
    print("\n\nExample 2: Another scenario")
    calculate_sales(1500, 2000, 3500,
                    Salesperson="Jane Smith",
                    Region="North",
                    Quarter="Q4")
    
    # Example 3: Only sales, no extra info
    print("\n\nExample 3: Only sales amounts")
    calculate_sales(1000, 2000, 3000, 4000)

if __name__ == "__main__":
    main()
