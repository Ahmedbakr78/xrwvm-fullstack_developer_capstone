from .models import CarMake, CarModel


def initiate():
    """Seed a few car makes and models (idempotent)."""
    if CarMake.objects.exists():
        print("Database already populated")
        return

    makes = [
        ("Toyota", "Japanese manufacturer known for reliability"),
        ("Honda", "Japanese manufacturer known for engines"),
        ("Ford", "American manufacturer"),
        ("BMW", "German premium manufacturer"),
    ]
    for name, desc in makes:
        CarMake.objects.create(name=name, description=desc)

    models = [
        ("Toyota", "Corolla", "SEDAN", 2022),
        ("Toyota", "RAV4", "SUV", 2023),
        ("Honda", "Civic", "SEDAN", 2022),
        ("Honda", "CR-V", "SUV", 2021),
        ("Ford", "F-150", "TRUCK", 2023),
        ("Ford", "Focus", "HATCHBACK", 2019),
        ("BMW", "X5", "SUV", 2023),
        ("BMW", "M4", "COUPE", 2022),
    ]
    for make_name, name, typ, year in models:
        make = CarMake.objects.get(name=make_name)
        CarModel.objects.create(car_make=make, name=name, type=typ, year=year)

    print("Database populated successfully")
