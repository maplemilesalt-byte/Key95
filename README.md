# Key95

Key95 generates text in this format:

```text
DDDYY-OEM-00NNNNN-ZZZZZ
```

Rules implemented:

- `DDD` is the day of year from `001` through `366`.
- `YY` is selected from dates between `1995-01-01` and `2003-12-31` inclusive.
- `OEM` is always kept intact.
- The seven-digit middle segment always starts with `00`.
- The sum of the middle segment's digits is divisible by 7.
- The final five digits are random.

## Usage

Generate one value:

```bash
python3 key95.py
```

Generate multiple values:

```bash
python3 key95.py 10
```

## Testing

```bash
python3 -m unittest
```
