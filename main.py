from memory import MemoryHierarchySimulator

def main():
    simulator = MemoryHierarchySimulator(
        ssd_size=64,
        dram_size=32,
        l3_size=16,
        l2_size=8,
        l1_size=4
    )

    simulator.load_ssd(list(range(1, 51)))

    operations = [
        ("read", 10),
        ("read", 20),
        ("write", 15),
        ("read", 10),
        ("read", 30),
    ]

    simulator.run_operations(operations)

    print(simulator.report())


if __name__ == "__main__":
    main()
