class CRC32Checksum:
    def __init__(self):
        self.polynomial = 0xedb88320
        self.table = self.generate_table()

    def generate_table(self):
        table = []
        for i in range(256):
            crc = i
            for j in range(8):
                if crc & 1:
                    crc = (crc >> 1) ^ self.polynomial
                else:
                    crc = crc >> 1
            table.append(crc)
        return table

    def calculate_checksum(self, data):
        crc = 0xffffffff
        for byte in data:
            crc = (crc >> 8) ^ self.table[(crc ^ byte) & 0xff]
        return crc ^ 0xffffffff

def main():
    crc32 = CRC32Checksum()
    data = b"Lorem ipsum dolor sit amet, consectetur adipiscing elit"
    checksum = crc32.calculate_checksum(data)
    print(f"Checksum: {checksum:08x}")

    data = b"Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua"
    checksum = crc32.calculate_checksum(data)
    print(f"Checksum: {checksum:08x}")

    data = b"Lorem ipsum dolor sit amet"
    checksum = crc32.calculate_checksum(data)
    print(f"Checksum: {checksum:08x}")

    import os
    import random

    for _ in range(10):
        data = os.urandom(1024)
        checksum = crc32.calculate_checksum(data)
        print(f"Checksum: {checksum:08x}")

    for _ in range(10):
        data = bytes([random.randint(0, 255) for _ in range(1024)])
        checksum = crc32.calculate_checksum(data)
        print(f"Checksum: {checksum:08x}")

if __name__ == "__main__":
    main()