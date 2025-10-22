#!/usr/bin/env python3
"""
XRP Vanity Address Generator - Python Version
Generates XRP wallet addresses containing specified keywords.
"""

import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock
from xrpl.wallet import Wallet
from xrpl.core import addresscodec


class VanityGenerator:
    """XRP Vanity Address Generator with multi-threading support."""

    def __init__(self, keywords, use_classic=False):
        """
        Initialize the vanity generator.

        Args:
            keywords: List of keywords to search for in addresses
            use_classic: If True, use classic r-addresses; else use X-addresses
        """
        self.keywords = [kw.lower() for kw in keywords]
        self.use_classic = use_classic
        self.attempts = 0
        self.lock = Lock()
        self.found = False

    def check_address(self, address):
        """
        Check if address contains any of the keywords at start or end.

        Args:
            address: The XRP address to check

        Returns:
            True if a keyword match is found, False otherwise
        """
        address_lower = address.lower()

        # For X-addresses, check after the 'X' prefix
        # For classic addresses, check after the 'r' prefix
        if self.use_classic:
            check_str = address_lower[1:]  # Skip 'r'
        else:
            check_str = address_lower[1:]  # Skip 'X'

        for keyword in self.keywords:
            if check_str.startswith(keyword) or check_str.endswith(keyword):
                return True
        return False

    def generate_single(self):
        """
        Generate a single wallet and check if it matches criteria.

        Returns:
            Wallet object if match found, None otherwise
        """
        with self.lock:
            self.attempts += 1

        wallet = Wallet.create()

        if self.use_classic:
            address = wallet.address
        else:
            # Convert to X-address format
            address = addresscodec.classic_address_to_xaddress(
                wallet.address, tag=None, is_test_network=False
            )

        if self.check_address(address):
            return wallet, address

        return None, None

    def worker(self, worker_id):
        """
        Worker function for multi-threaded generation.

        Args:
            worker_id: Identifier for this worker thread

        Returns:
            Tuple of (wallet, address) if found, None otherwise
        """
        while not self.found:
            wallet, address = self.generate_single()

            if wallet:
                with self.lock:
                    if not self.found:
                        self.found = True
                        return wallet, address

        return None, None

    def generate(self, num_threads=1):
        """
        Generate vanity address using multiple threads.

        Args:
            num_threads: Number of threads to use for generation

        Returns:
            Dictionary containing wallet details if found
        """
        print(f"Searching for XRP address containing: {', '.join(self.keywords)}")
        print(f"Using {num_threads} thread(s)")
        print(f"Address format: {'Classic (r...)' if self.use_classic else 'X-address (X...)'}")
        print("Generating... (this may take a while depending on keyword length)\n")

        start_time = time.time()

        with ThreadPoolExecutor(max_workers=num_threads) as executor:
            futures = [executor.submit(self.worker, i) for i in range(num_threads)]

            # Display progress
            while not self.found:
                time.sleep(1)
                with self.lock:
                    attempts = self.attempts
                    elapsed = time.time() - start_time
                    rate = attempts / elapsed if elapsed > 0 else 0
                    print(f"\rAttempts: {attempts:,} | Rate: {rate:.0f} addr/sec | "
                          f"Time: {elapsed:.1f}s", end='', flush=True)

            # Get result from the thread that found it
            for future in as_completed(futures):
                result = future.result()
                if result and result[0]:
                    wallet, address = result

                    # Cancel other threads
                    for f in futures:
                        f.cancel()

                    elapsed = time.time() - start_time
                    print(f"\n\nFound match after {self.attempts:,} attempts in {elapsed:.2f} seconds!")
                    print("=" * 70)
                    print(f"Address:     {address}")
                    print(f"Classic:     {wallet.address}")
                    print(f"Public Key:  {wallet.public_key}")
                    print(f"Private Key: {wallet.private_key}")
                    print(f"Seed:        {wallet.seed}")
                    print("=" * 70)
                    print("\nWARNING: Keep your seed and private key secure!")
                    print("Never share them with anyone!")

                    return {
                        'address': address,
                        'classic_address': wallet.address,
                        'public_key': wallet.public_key,
                        'private_key': wallet.private_key,
                        'seed': wallet.seed,
                        'attempts': self.attempts,
                        'time': elapsed
                    }

        return None


def main():
    """Main entry point for the vanity address generator."""
    parser = argparse.ArgumentParser(
        description='Generate XRP vanity addresses containing specified keywords.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s hello world           # Search for addresses containing 'hello' or 'world'
  %(prog)s -t 4 crypto           # Use 4 threads to search for 'crypto'
  %(prog)s -t 8 -c moon stars    # Use 8 threads, classic r-addresses, search for 'moon' or 'stars'

Note: Longer keywords take exponentially longer to find.
      Use more threads to speed up the search.
        """
    )

    parser.add_argument('keywords', nargs='+', help='Keywords to search for in the address')
    parser.add_argument('-t', '--threads', type=int, default=1,
                        help='Number of threads to use (default: 1)')
    parser.add_argument('-c', '--classic', action='store_true',
                        help='Use classic r-addresses instead of X-addresses')

    args = parser.parse_args()

    if args.threads < 1:
        print("Error: Number of threads must be at least 1")
        sys.exit(1)

    try:
        generator = VanityGenerator(args.keywords, use_classic=args.classic)
        result = generator.generate(num_threads=args.threads)

        if not result:
            print("\nSearch cancelled or failed.")
            sys.exit(1)

    except KeyboardInterrupt:
        print("\n\nSearch cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
