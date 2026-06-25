"""Task 1: Bloom filter password uniqueness checks."""


class BloomFilter:
    """Simple Bloom filter implementation."""

    def __init__(self, size: int, num_hashes: int):
        """Initialize the Bloom filter."""
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [False] * size

    def add(self, item):
        """Add an item to the Bloom filter."""
        for index in self._get_hashes(item):
            self.bit_array[index] = True

    def __contains__(self, item):
        """Return whether an item may be in the Bloom filter."""
        return all(self.bit_array[index] for index in self._get_hashes(item))

    def _get_hashes(self, item):
        """Generate hash indexes for an item."""
        indexes = []

        for i in range(self.num_hashes):
            hash_value = hash(f"{i}:{item}")
            indexes.append(hash_value % self.size)

        return indexes


def check_password_uniqueness(bloom_filter, new_passwords):
    """Check whether password values are unique."""
    results = {}

    for password in new_passwords:
        if not isinstance(password, str) or password == "":
            results[password] = "некоректне значення"
        elif password in bloom_filter:
            results[password] = "вже використаний"
        else:
            results[password] = "унікальний"
            bloom_filter.add(password)

    return results


if __name__ == "__main__":
    existing_passwords = [
        "password123",
        "admin123",
        "qwerty123",
    ]

    new_passwords_to_check = [
        "password123",
        "newpassword",
        "admin123",
        "guest",
        "",
        None,
        123,
    ]

    bloom = BloomFilter(size=1000, num_hashes=3)

    for password in existing_passwords:
        bloom.add(password)

    results = check_password_uniqueness(bloom, new_passwords_to_check)

    for password, status in results.items():
        print(f"Пароль '{password}' - {status}.")
