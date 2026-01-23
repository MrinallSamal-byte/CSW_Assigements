"""
Assignment 3 - Question 7
WriteaPythongeneratorfunctioncalledsensor data streamthatsimulatesincom- L2,L3 ingtemperaturereadingsfromasensor. • The generator should yield a new random temperature value between 20°C and30°Ceachtimeitiscalled. • Demonstratehowtousethisgeneratortoprocessandprintthefirst10sensor readings. Thisexercisewillhelpyouunderstandhowgeneratorscanbeusedtosimulatereal- timedatastreamsandmanagecontinuousdataflowefficiently. 3Q8. WriteaPythonscriptthattakesseveralnumbersascommand-lineargumentsand L2,L3 printstheirsum. • Usesys.argvtoaccessthenumbersfromthecommandline. • Ensurethescriptignoresthefilenamewhilecalculatingthesum. • Displayaclearerrormessageifanyargumentisnotavalidnumber. • Showasamplecommand-lineusageandtheexpectedoutput. ExampleOutput: Command: python sumargs.py 10 20 30 40 Output: Sum of numbers: 100 Command: python sumargs.py 10 20 abc 30 Error: Invalid input ’abc’. Please enter only numbers. 4
"""

# Solution for Question 7

import random

def sensor_data_stream():
    """
    Generator function that simulates incoming temperature readings from a sensor.
    Yields random temperature values between 20°C and 30°C.
    
    Yields:
        float: Random temperature reading
    """
    while True:
        # Generate random temperature between 20 and 30 degrees Celsius
        temperature = random.uniform(20, 30)
        yield temperature

def main():
    """Main function for Question 7"""
    print("Sensor Data Stream Simulator")
    print("="*60)
    print("Simulating temperature sensor readings (20°C - 30°C)")
    print("="*60)
    
    # Create generator instance
    sensor = sensor_data_stream()
    
    # Process and print first 10 sensor readings
    print("\nFirst 10 Sensor Readings:")
    for i in range(1, 11):
        temperature = next(sensor)
        print(f"  Reading {i:2d}: {temperature:.2f}°C")
    
    # Additional demonstration: Process readings with conditions
    print("\n" + "="*60)
    print("Processing 10 more readings with temperature warnings:")
    print("="*60)
    
    for i in range(1, 11):
        temp = next(sensor)
        
        if temp < 22:
            status = "LOW"
        elif temp > 28:
            status = "HIGH"
        else:
            status = "NORMAL"
        
        print(f"  Reading {i:2d}: {temp:.2f}°C [{status}]")

if __name__ == "__main__":
    main()
