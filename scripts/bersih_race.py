"""Hapus data uji race test (kegiatan berjudul "RACE TEST (hapus)") beserta pendaftarannya.

CATATAN: ini REKONSTRUKSI dari keterangan proyek, bukan berkas asli yang dipakai
saat pengerjaan. Belum pernah dijalankan terhadap AWS.

Pakai:  python scripts/bersih_race.py <nama-tabel> <region> [--hapus]
Tanpa --hapus hanya menghitung item (dry run).
"""
import sys

import boto3
from boto3.dynamodb.conditions import Attr, Key

TITLE = "RACE TEST (hapus)"


def paginate(method, **kwargs):
    while True:
        page = method(**kwargs)
        yield from page["Items"]
        if "LastEvaluatedKey" not in page:
            return
        kwargs["ExclusiveStartKey"] = page["LastEvaluatedKey"]


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--hapus"]
    if len(args) != 2:
        sys.exit(__doc__)
    table = boto3.resource("dynamodb", region_name=args[1]).Table(args[0])
    events = paginate(table.scan, FilterExpression=Attr("title").eq(TITLE) & Attr("SK").eq("META"))
    keys = [
        {"PK": item["PK"], "SK": item["SK"]}
        for event in events
        for item in paginate(table.query, KeyConditionExpression=Key("PK").eq(event["PK"]))
    ]
    if "--hapus" not in sys.argv:
        print(f"dry run: {len(keys)} item akan dihapus")
        return
    print(f"menghapus {len(keys)} item ...")
    with table.batch_writer() as batch:
        for key in keys:
            batch.delete_item(Key=key)
    print("selesai")


if __name__ == "__main__":
    main()
