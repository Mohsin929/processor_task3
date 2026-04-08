from collections import deque

class MemoryLevel:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.storage = deque()

    def has(self, data):
        return data in self.storage

    def add(self, data):
        if data in self.storage:
            return

        if len(self.storage) >= self.capacity:
            evicted = self.storage.popleft()
            print(f"{self.name}: Evicted {evicted}")

        self.storage.append(data)

    def __str__(self):
        return f"{self.name}: {list(self.storage)}"


class MemoryHierarchySimulator:
    def __init__(self, ssd_size, dram_size, l3_size, l2_size, l1_size):
        if not (ssd_size > dram_size > l3_size > l2_size > l1_size):
            raise ValueError("Sizes must satisfy SSD > DRAM > L3 > L2 > L1")

        self.levels = {
            "SSD": MemoryLevel("SSD", ssd_size),
            "DRAM": MemoryLevel("DRAM", dram_size),
            "L3": MemoryLevel("L3", l3_size),
            "L2": MemoryLevel("L2", l2_size),
            "L1": MemoryLevel("L1", l1_size),
        }

        self.order = ["SSD", "DRAM", "L3", "L2", "L1"]
        self.clock = 0
        self.trace = []
        self.stats = {
            "hits": 0,
            "misses": 0,
            "reads": 0,
            "writes": 0
        }

    def load_ssd(self, data):
        for d in data:
            self.levels["SSD"].add(d)

    def move_up(self, data, start):
        idx = self.order.index(start)

        for i in range(idx, len(self.order) - 1):
            src = self.order[i]
            dst = self.order[i + 1]

            self.clock += 1
            self.trace.append(f"Cycle {self.clock}: {data} moved {src} -> {dst}")
            self.levels[dst].add(data)

        self.trace.append(f"Cycle {self.clock}: CPU accessed instruction {data}")

    def read(self, data):
        self.stats["reads"] += 1
        self.trace.append(f"READ {data}")

        for level in reversed(self.order):
            if self.levels[level].has(data):
                self.stats["hits"] += 1
                self.trace.append(f"Found in {level}")
                self.move_up(data, level)
                return

        self.stats["misses"] += 1
        self.trace.append(f"MISS: instruction {data} not found in any level")

    def write(self, data):
        self.stats["writes"] += 1
        self.trace.append(f"WRITE {data}")

        if not self.levels["L1"].has(data):
            self.levels["L1"].add(data)

        self.clock += 1
        self.trace.append(f"Cycle {self.clock}: CPU wrote instruction {data} into L1")

    def run_operations(self, ops):
        for op, val in ops:
            if op.lower() == "read":
                self.read(val)
            elif op.lower() == "write":
                self.write(val)
            else:
                self.trace.append(f"Invalid operation: {op}")

    def report(self):
        result = "=== MEMORY CONFIGURATION ===\n"
        for level in self.order:
            result += f"{level}: size = {self.levels[level].capacity}\n"

        result += "\n=== TRACE ===\n"
        result += "\n".join(self.trace)

        result += "\n\n=== STATISTICS ===\n"
        for key, value in self.stats.items():
            result += f"{key}: {value}\n"

        result += "\n=== FINAL STATE ===\n"
        for level in self.order:
            result += str(self.levels[level]) + "\n"

        return result