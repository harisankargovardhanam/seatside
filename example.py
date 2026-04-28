from datetime import datetime, timezone
from seatside import predict, PredictIn, SeatsideError

inp = PredictIn(
    origin="JFK",
    destination="LHR",
    dep_utc=datetime(2025, 6, 21, 22, 0, tzinfo=timezone.utc),
    block_time_min=420,
    event="sunrise",
    aircraft_type="B777",
)

try:
    result = predict(inp)
    print(f"Sit on the {'left (A)' if result.side == 'A' else 'right (F)'} side")
    print(f"Confidence : {result.confidence * 100:.0f}%")
    print(f"Best rows  : {', '.join(result.rowBands)}")
except SeatsideError as e:
    print(f"Error: {e}")
