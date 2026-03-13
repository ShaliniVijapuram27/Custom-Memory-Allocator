class MemoryAllocator:

    def __init__(self, size):
        self.memory_size = size
        self.blocks = [(0, size, False)]  
  
    def malloc_first_fit(self, request):

        for i, block in enumerate(self.blocks):

            start, size, allocated = block

            if not allocated and size >= request:

                self.blocks.pop(i)

                self.blocks.insert(i, (start, request, True))

                if size > request:
                    self.blocks.insert(i+1, (start+request, size-request, False))

                print("Allocated at address:", start)
                return start

        print("Allocation failed")
        return None

    def malloc_best_fit(self, request):

        best_index = None
        best_size = float("inf")

        for i, block in enumerate(self.blocks):

            start, size, allocated = block

            if not allocated and size >= request and size < best_size:
                best_size = size
                best_index = i

        if best_index is None:
            print("Allocation failed")
            return None

        start, size, _ = self.blocks.pop(best_index)

        self.blocks.insert(best_index, (start, request, True))

        if size > request:
            self.blocks.insert(best_index+1, (start+request, size-request, False))

        print("Allocated at address:", start)
        return start

    def free(self, address):

        for i, block in enumerate(self.blocks):

            start, size, allocated = block

            if start == address and allocated:

                self.blocks[i] = (start, size, False)
                print("Memory freed")

                self.merge()
                return

        print("Invalid address")

    def merge(self):

        merged = []
        prev = None

        for block in self.blocks:

            if prev and not prev[2] and not block[2]:
                prev = (prev[0], prev[1] + block[1], False)

            else:
                if prev:
                    merged.append(prev)
                prev = block

        if prev:
            merged.append(prev)

        self.blocks = merged

    def display(self):

        print("\nMemory Blocks:")

        for start, size, allocated in self.blocks:

            status = "Allocated" if allocated else "Free"

            print("Address:", start, "| Size:", size, "|", status)
size = int(input("Enter total memory size: "))

allocator = MemoryAllocator(size)

while True:

    print("\n1. malloc (First Fit)")
    print("2. malloc (Best Fit)")
    print("3. free")
    print("4. Display Memory")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        req = int(input("Enter memory request: "))
        allocator.malloc_first_fit(req)

    elif choice == "2":

        req = int(input("Enter memory request: "))
        allocator.malloc_best_fit(req)

    elif choice == "3":

        addr = int(input("Enter address to free: "))
        allocator.free(addr)

    elif choice == "4":

        allocator.display()

    elif choice == "5":
        print("Program exited")
        break

    else:
        print("Invalid choice")