letter = "Hey My name is {} and i belong from {}"
country = "India"
name = "Ritu"
print(letter.format(name,country))

letter1 = "Hey My name is {1} and i belong from {0}"
country = "India"
name = "Ritu"
print(letter1.format(country,name))

# f-string 

print(f"Hey My name is {name} and i belong from {country}")
print(f"we use f-string like this ..Hey My name is {{name}} and i belong from {{country}}")

price = 49.0999
txt = f"For only {price:.2f} dollars.."
print(txt)

print(txt.format(price =  49.0999))

print(type(f"{2*30}"))
