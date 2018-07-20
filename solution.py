from collections import OrderedDict


class LFUCache:
    """Evict the least frequently used key, breaking ties by least recent use."""
    def __init__(self, capacity):
        if capacity < 0:
            raise ValueError("negative capacity")
        self.capacity = capacity
        self.entries = {}
        self.groups = {}
        self.minimum = 0

    def _touch(self, key, value):
        _, count = self.entries[key]
        del self.groups[count][key]
        if not self.groups[count]:
            del self.groups[count]
            if self.minimum == count:
                self.minimum += 1
        self.entries[key] = value, count + 1
        self.groups.setdefault(count + 1, OrderedDict())[key] = None

    def get(self, key):
        if key not in self.entries:
            return None
        value, _ = self.entries[key]
        self._touch(key, value)
        return value

    def put(self, key, value):
        if self.capacity == 0:
            return
        if key in self.entries:
            self._touch(key, value)
            return
        if len(self.entries) == self.capacity:
            group = self.groups[self.minimum]
            oldest, _ = group.popitem(last=False)
            del self.entries[oldest]
            if not group:
                del self.groups[self.minimum]
        self.minimum = 1
        self.entries[key] = value, 1
        self.groups.setdefault(1, OrderedDict())[key] = None
