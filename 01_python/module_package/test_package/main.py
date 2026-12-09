import test_package.module_a as a
inport test_package.module_b as b

print(a.variable_a)
print(b.variable_b)

from test_package import *

print(module_a.variable_a)
print(module_b.variable_b)

