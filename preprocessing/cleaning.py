from pathlib import Path

import pandas as pd


# cleaning.py berada di preprocessing/, sedangkan data berada satu level di atasnya.
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = (
    BASE_DIR
    / "data"
    / "raw"
    / "Dataset_pH_EC_Kelembapan_Klasifikasi_Akar.xlsx"
)
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "data_clean.xlsx"


def clean_data(input_file: Path) -> pd.DataFrame:
    """Membaca dan membersihkan data raw tanpa mengubah file sumber."""

    # Sheet Data adalah data utama; sheet Tabel Kondisi hanya berisi keterangan.
    df = pd.read_excel(input_file, sheet_name="Data")

    # Menyeragamkan nama kolom.
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )
    df = df.rename(columns={"hum": "humidity", "level_bahaya": "danger_level"})

    # Membersihkan spasi pada kolom teks.
    text_columns = df.select_dtypes(include="object").columns
    for column in text_columns:
        df[column] = df[column].str.strip()

    # Memastikan fitur numerik.
    numeric_columns = ["no", "ph", "ec", "humidity"]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Menyeragamkan spasi pada label.
    df["danger_level"] = df["danger_level"].str.replace(r"\s+", " ", regex=True)

    # Label output cleaning menggunakan bahasa Inggris.
    label_translation = {
        "Aman": "Safe",
        "Ringan": "Low",
        "Sedang": "Medium",
        "Tinggi": "High",
        "Sangat Tinggi": "Very High",
    }
    df["danger_level"] = df["danger_level"].replace(label_translation)

    # Menghapus baris duplikat dan merapikan index.
    df = df.drop_duplicates().reset_index(drop=True)

    # Validasi kolom wajib dan nilai kosong.
    required_columns = numeric_columns + ["danger_level"]
    missing_columns = set(required_columns) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Kolom wajib tidak ditemukan: {sorted(missing_columns)}")

    missing = df[required_columns].isna().sum()
    if missing.any():
        raise ValueError(f"Nilai kosong ditemukan:\n{missing[missing > 0]}")

    # Validasi ID agar tidak ada No. yang berulang.
    if df["no"].duplicated().any():
        duplicate_count = int(df["no"].duplicated().sum())
        raise ValueError(f"ID duplikat ditemukan: {duplicate_count} baris")

    # Validasi rentang nilai pengukuran.
    valid_ranges = {
        "ph": (0, 14),
        "ec": (0, None),
        "humidity": (0, 100),
    }
    for column, (minimum, maximum) in valid_ranges.items():
        invalid = (df[column] < minimum)
        if maximum is not None:
            invalid = invalid | (df[column] > maximum)
        if invalid.any():
            raise ValueError(
                f"Nilai di luar rentang wajar pada {column}: "
                f"{int(invalid.sum())} baris"
            )

    # Validasi label setelah translasi.
    expected_labels = {"Safe", "Low", "Medium", "High", "Very High"}
    unexpected_labels = set(df["danger_level"].unique()) - expected_labels
    if unexpected_labels:
        raise ValueError(f"Label tidak dikenal: {sorted(unexpected_labels)}")

    return df


def main() -> None:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"File dataset tidak ditemukan: {INPUT_FILE}")

    cleaned = clean_data(INPUT_FILE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    cleaned.to_excel(OUTPUT_FILE, index=False)

    print(f"Berhasil membersihkan {len(cleaned):,} baris.")
    print(f"File hasil: {OUTPUT_FILE}")
    print("Distribusi label:")
    print(cleaned["danger_level"].value_counts().to_string())


if __name__ == "__main__":
    main()
