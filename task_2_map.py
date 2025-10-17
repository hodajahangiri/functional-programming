from rich.console import Console
console = Console()
# Task 2: Map Function with Temperature Data
weather_data = [
    {'city': 'New York', 'temp_celsius': 22, 'humidity': 65},
    {'city': 'London', 'temp_celsius': 15, 'humidity': 80},
    {'city': 'Tokyo', 'temp_celsius': 28, 'humidity': 70},
    {'city': 'Sydney', 'temp_celsius': 18, 'humidity': 60},
    {'city': 'Dubai', 'temp_celsius': 35, 'humidity': 45}
]

# TODO: Use map() with lambda or user defined function to add Fahrenheit and Kelvin temperatures
# Formula: Fahrenheit = (Celsius × 9/5) + 32
# Formula: Kelvin = Celsius + 273.15
weather_converted = list(map(lambda data: {'city': data['city'], 'temp_celsius': data['temp_celsius'], 'temp_fahrenheit': (data['temp_celsius'] * 1.8) + 32, 'temp_kelvin': data['temp_celsius'] + 273.15, 'humidity': data['humidity']},weather_data))

# Test your result
console.print("\n[blue]=========== Task 2: Temperature Conversions: ==========")
for data in weather_converted:
    console.print(f"[green]{data['city']}:")
    console.print(f"  Celsius: [red] {data['temp_celsius']}[/red]°C")
    console.print(f"  Fahrenheit: [red]{data['temp_fahrenheit']:.1f}[/red]°F")
    console.print(f"  Kelvin: [red]{data['temp_kelvin']:.1f}[/red]K")

