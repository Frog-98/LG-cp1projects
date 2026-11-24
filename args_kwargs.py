#LG,  *args **kwargs notes

def hello(name, *args):
    print(args)
    for first in args:
        print(f"Hello {first} {name}!")

hello("LaRose", "Alex", "Katie", "Amdrew", "Tia", "Treyson", "Xavier", "Jake")

hello("Kringle", "Kris")


def clean(data, decimals= 0,**kwargs):
    if kwargs.get("type") == "str":
        return "there is no data."
    if kwargs.get("type") == "str":
        return data.strip().lower()
    elif kwargs.get("type") == "int":
        return int(kwargs.get("type"))
    elif kwargs.get("type") == "float":
        if kwargs.get("decimals"):
            decimals = kwargs.get("decimals")
        return round(float(data), decimals)
    elif kwargs.get("type") == "list":
        return str(f"{x}, " for x in data)
    elif kwargs.get("type") == "bool":
        return f"{data}"
    else:
        return "No data type given"
    

print(clean( data="3.1415", decimals=3))
print(clean(data="utah", type = "str"))
print(clean([4, 5, 8]))
