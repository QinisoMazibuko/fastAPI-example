# Basics 

# Variables 

product = "Laptop"
unit_price = 2.5 #float 
quantity = 10 #int
vat_rate = 0.15 #15%
disscount = 0.1 #10%
# Calculations

sub_total = unit_price * quantity
discounted = sub_total * disscount
vat_amount = (sub_total - discounted) * vat_rate
total = sub_total + vat_amount

# Output

print("Product:", product)
print("Sub Total:", sub_total)
print("VAT Amount:", vat_amount)
print("Total:", total)
