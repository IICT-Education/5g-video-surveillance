from datetime import datetime, UTC
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS
import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger("telemetry")

# -----------------------------
# InfluxDB telemetry config
# -----------------------------
INFLUX_URL = "http://localhost:8086"
INFLUX_TOKEN = "5glabtoken"
INFLUX_ORG = "5g-lab"
INFLUX_BUCKET = "video_metrics"

def init_influx():
    """Initialize InfluxDB client."""
    try:
        # TASK: 1. Create an Write API with Synchronous write option using the InfluxDBClient  
        write_api = None

        logger.info("Connected to InfluxDB at %s", INFLUX_URL)
        return write_api
    except Exception as e:
        logger.warning("Failed to connect to InfluxDB: %s", e)
        return None


def write_point(
    write_api,
    tags: dict,
    fields: dict
):
    """Write a telemetry data point to InfluxDB safely and consistently.

    Args:
        write_api: Active InfluxDB Write API (from init_influx()).
        tags (dict): Tag key–value pairs (categorical metadata).
        fields (dict): Field key–value pairs (numeric/string metrics).
    """
    if not write_api:
        if logger:
            logger.debug("Skipping InfluxDB write (no active connection).")
        return

    try:
        point = Point("video_stream").time(datetime.now(UTC), WritePrecision.MS)

        for k, v in tags.items():
            point.tag(str(k), str(v))

        for k, v in fields.items():
            # enforce explicit numeric typing to avoid type conflicts
            if isinstance(v, bool):
                point.field(k, bool(v))
            elif isinstance(v, int):
                point.field(k, int(v))
            elif isinstance(v, float):
                point.field(k, float(v))
            else:
                point.field(k, str(v))
        # TASK: 2. Use the write_api to write the point to the influxDB  
        write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)

    except Exception as e:
        if logger:
            logger.warning("Failed to write point to InfluxDB: %s", e)
