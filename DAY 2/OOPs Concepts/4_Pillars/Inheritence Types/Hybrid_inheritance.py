# 5. Hybrid Inheritance

# A combination of two or more inheritance patterns.

class A:
    def method_a(self):
        print("Method A")

class B(A):
    def method_b(self):
        print("Method B")

class C(A):
    def method_c(self):
        print("Method C")

class D(B, C):
    def method_d(self):
        print("Method D")

obj = D()
obj.method_a()  # Method A
obj.method_b()  # Method B
obj.method_c()  # Method C
obj.method_d()  # Method D