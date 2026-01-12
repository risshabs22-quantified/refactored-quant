import csv
import re
from datetime import datetime


def _extract_number(s):
    if s is None: 
        return None
    m = re.search(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", s.replace(',', ''))
    return m.group(0) if m else None


def load_prices(filename):
    dates = []
    closes = []

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            sample = file.read(2048)
            file.seek(0)

            # Try to detect delimiter (prefer tab or comma)
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=',\t;')
                delim = dialect.delimiter
            except Exception:
                delim = ','

            reader = csv.DictReader(file, delimiter=delim)

            # Normalize header names
            if reader.fieldnames:
                reader.fieldnames = [h.strip() for h in reader.fieldnames]

            for i, row in enumerate(reader):
                if i == 0:
                    print("CSV columns found:", reader.fieldnames)

                date_str = None
                close_str = None

                if isinstance(row, dict):
                    date_str = row.get('Date') or row.get('date')
                    close_str = row.get('Close') or row.get('Adj Close') or row.get('close')
                else:
                    # fallback if DictReader didn't split correctly
                    parts = list(filter(None, row))
                    if len(parts) >= 5:
                        date_str = parts[0]
                        close_str = parts[4]

                if not close_str:
                    continue

                num = _extract_number(close_str)
                if not num:
                    continue

                # Try multiple date formats
                date = None
                for fmt in ('%Y-%m-%d', '%b %d, %Y', '%B %d, %Y'):
                    try:
                        date = datetime.strptime(date_str.strip(), fmt).date()
                        break
                    except Exception:
                        continue

                if date is None:
                    continue

                try:
                    close = float(num)
                except Exception:
                    continue

                dates.append(date)
                closes.append(close)

        print(f"✅ Loaded {len(dates)} days successfully!")
        return dates, closes

    except FileNotFoundError:
        print("❌ ERROR: prices.csv not found in this folder!")
        return [], []
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return [], []
