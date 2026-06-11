class HashSet:
    def __init__(self, size=11):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def add(self, key):
        i = self._hash(key)

        if key in self.buckets[i]:
            return  # ya existe, no se repite

        self.buckets[i].append(key)

    def remove(self, key):
        i = self._hash(key)

        if key in self.buckets[i]:
            self.buckets[i].remove(key)

    def contains(self, key):
        i = self._hash(key)
        return key in self.buckets[i]

    def display(self):
        for i in range(self.size):
            print(i, "→", self.buckets[i])

hs = HashSet()

hs.add(9)
hs.add(26)
hs.add(50)
hs.add(15)
hs.add(2)

print(hs.contains(15))  # True
print(hs.contains(99))  # False

hs.remove(15)

hs.display()