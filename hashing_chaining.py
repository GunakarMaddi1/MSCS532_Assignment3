import time
import random

class HashTableChaining:
    def __init__(self, size=10):
        
        self.size = size # number of buckets in hash table
        self.table = [[] for _ in range(size)] # create empty buckets for chaining
        self.count = 0

    def _hash(self, key): # Hash function to convert key into an index between 0 and size-1
        return hash(key) % self.size

    def insert(self, key, value):
        idx = self._hash(key)
        bucket = self.table[idx]

        for i, (k, v) in enumerate(bucket): # check if key exists already
            if k == key:
                bucket[i] = (key, value)  # update
                return
        
        bucket.append((key, value)) # if key does not exist, append new pair
        self.count += 1

    def search(self, key):
        idx = self._hash(key)
        bucket = self.table[idx]

        for (k, v) in bucket:
            if k == key:
                return v

        return None

    def delete(self, key):
        idx = self._hash(key)
        bucket = self.table[idx]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.count -= 1
                return True

        return False

    def load_factor(self):
        return self.count / self.size

def demo():
    ht = HashTableChaining(size=10)

    # insert few values
    ht.insert("University", 100)
    ht.insert("Cumberlands", 200)
    ht.insert("Williamsburg", 300)

    # search values
    print("University value:", ht.search("University"))
    print("Cumberlands value:", ht.search("Cumberlands"))

    # update existing key
    ht.insert("University", 999)
    print("updated University value:", ht.search("University"))

    # delete key
    print("delete Cumberlands:", ht.delete("Cumberlands"))
    print("Cumberlands value after delete:", ht.search("Cumberlands"))

    # load factor
    print("load factor:", ht.load_factor())

def load_factor_experiment():
    ht = HashTableChaining(size=100)

    for i in range(500): 
        ht.insert(i, i * 10)

    # measure search time for random lookups
    start = time.perf_counter()
    for _ in range(10000):
        key = random.randint(0, 499)
        ht.search(key)
    end = time.perf_counter()

    print("\nSearch time for 10,000 searches:", end - start)
    print("Final load factor:", ht.load_factor())

if __name__ == "__main__":
    demo()
    load_factor_experiment()