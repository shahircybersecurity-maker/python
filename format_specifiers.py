# format specifiers = {:flags} format a value based on what
# flags are inserted

# . (number)f = round to that many decimal places (fixed point)

# : (number) = allocate that many spaces

# :03 = allocate and zero pad that many spaces

# :< = left justify

# :> = right justify

# :^ = center align

# :+ = use a plus sign to indicate positive value

# := = place sign to leftmost position

# : = insert a space before positive numbers
# :, = comma separator 


tabibcode1= 3444.56789
if tabibcode1 > 100:
    print(f"tabibcode1: {tabibcode1:,.2f}")
elif tabibcode1 > 10:
    print(f"tabibcode1: {tabibcode1:+.3f}")
elif not tabibcode1 > 10:
    print(f"tabibcode1: {tabibcode1:.4f}")
else:
    print(f"tabibcode1: {tabibcode1:.5f}")            

tabibcode2= 89.98765
tabibcode3= 9.98765



print(f"tabibcode1: {tabibcode1:.2f}")
print(f"tabibcode2: {tabibcode2:.3f}")
print(f"tabibcode3: {tabibcode3:10.2f}")
print(f"tabibcode1: {tabibcode1:+10.2f}")
print(f"tabibcode2: {tabibcode2:>10.2f}")
print(f"tabibcode3: {tabibcode3:<10.2f}")
print(f"tabibcode1: {tabibcode1:=+10.2f}")
print(f"tabibcode2: {tabibcode2: ,.2f}")
print(f"tabibcode3: {tabibcode3:^10.2f}")