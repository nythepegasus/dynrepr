import unittest

from dynrepr import dynrepr, Filters


# supports type checking!           # this fails type checking!
not8:  Filters = [lambda v: v != 8] # , lambda _: 84]
fnone: Filters = [lambda v: v is not None]
adv:   Filters = [lambda v: v is not None and v != 8]


# works with __slots__ classes
@dynrepr
class A:
    __slots__ = ('x', 'y')

    def __init__(self, x: int, y: int):
        self.x, self.y = x, y


# works with __dict__ classes
# also provides basic attribute filtering!
@dynrepr('y')
class B:
    def __init__(self, x: int, y: int):
        self.x, self.y = x, y


# can be called with no parameters
# equivalent to @dynrepr
@dynrepr()
class C: pass


# provides option for more advanced filtering
@dynrepr(filters=fnone)
class D:
    def __init__(self, x: int, y: int | None = None):
        self.x, self.y = x, y


# demonstrate showing by default
@dynrepr
class E:
    def __init__(self, x: int, y: int | None = None):
        self.x, self.y = x, y


# even subclassing works!
class F(D): pass


# even a bit more complex subclassing!
# this sets this subclass to a custom repr
# all its children will use this, or its own!
@dynrepr('x', 'z', filters=fnone)
class G(D):
    def __init__(self, x: int, y: int | None = None, z: int | None = None):
        self.x, self.y, self.z = x, y, z


# reset in another child subclass
@dynrepr
class H(G): pass


# can filter anything!
@dynrepr(filters=not8)
class I(G): pass


# can filter multiple things!
@dynrepr(filters=adv)
class J(G): pass


class TestRepr(unittest.TestCase):
    def setUp(self):
        self.a = A(8, 4)
        self.b = B(8, 4)
        self.c = C()
        self.d = D(8)
        self.e = E(8)
        self.f = F(8)
        self.g = (G(8), G(8, 4), G(8, z=0))
        self.h = H(8)
        self.i = I(8)
        self.j = J(8, 4)
    
    def test_AreprEquals(self):
        self.assertEqual(repr(self.a), "A(x=8, y=4)", "incorrect value")

    def test_BreprEquals(self):
        self.assertEqual(repr(self.b), "B(y=4)", "incorrect value")

    def test_CreprEquals(self):
        self.assertEqual(repr(self.c), "C()", "incorrect value")

    def test_DreprEquals(self):
        self.assertEqual(repr(self.d), "D(x=8)", "incorrect value")

    def test_EreprEquals(self):
        self.assertEqual(repr(self.e), "E(x=8, y=None)", "incorrect value")

    def test_FreprEquals(self):
        self.assertEqual(repr(self.f), "F(x=8)", "incorrect value")

    def test_GreprEquals(self):
        self.assertEqual(repr(self.g), "(G(x=8), G(x=8), G(x=8, z=0))", "incorrect value")

    def test_HreprEquals(self):
        self.assertEqual(repr(self.h), "H(x=8, y=None, z=None)", "incorrect value")

    def test_IreprEquals(self):
        self.assertEqual(repr(self.i), "I(y=None, z=None)", "incorrect value")

    def test_JreprEquals(self):
        self.assertEqual(repr(self.j), "J(y=4)", "incorrect value")

    def test_throws(self):
        with self.assertRaises(TypeError):
            @dynrepr # type: ignore # we wanna fail on purpose
            def fails(): pass
        with self.assertRaises(TypeError):
            @dynrepr() # type: ignore # we wanna fail on purpose
            def fails(): pass
            del fails


if __name__ == '__main__': unittest.main()

