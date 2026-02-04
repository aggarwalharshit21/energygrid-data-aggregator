from api_client import EnergyGridClient
from utils import generate_serials


BATCH_SIZE = 10


def create_batches(data, size):
    for i in range(0, len(data), size):
        yield data[i:i + size]


def main():

    client = EnergyGridClient()

    serials = generate_serials()

    batches = list(create_batches(serials, BATCH_SIZE))

    all_results = []

    print(f"Total Batches: {len(batches)}")

    for i, batch in enumerate(batches, 1):

        print(f"Processing batch {i}/{len(batches)}")

        data = client.send_batch(batch)

        all_results.extend(data)

    print("\nCompleted!")
    print(f"Total Devices Fetched: {len(all_results)}")

    # Optional: Print Sample
    print("\nSample Result:")
    print(all_results[:3])


if __name__ == "__main__":
    main()
