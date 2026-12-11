#  1.What does the id() function return?
# -->The id() function returns the unique identity of object 

#  2.Is the value returned by id() same for two variables holding the same value?
# --> Yes as we see in Q2 both variables have the same ID because Python uses same object for both variables.

# Example

a=10
b=10

print(id(a))
print(id(b))