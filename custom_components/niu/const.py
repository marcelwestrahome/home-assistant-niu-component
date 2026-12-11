ACCOUNT_BASE_URL = "https://account-fk.niu.com"
LOGIN_URI = "/v3/api/oauth2/token"
API_BASE_URL = "https://app-api-fk.niu.com"
MOTOR_BATTERY_API_URI = "/v3/motor_data/battery_info"
MOTOR_INDEX_API_URI = "/v5/scooter/motor_data/index_info"
MOTOINFO_LIST_API_URI = "/v5/scooter/list"
MOTOINFO_ALL_API_URI = "/motoinfo/overallTally"
TRACK_LIST_API_URI = "/v5/track/list/v2"
# FIRMWARE_BAS_URL = '/motorota/getfirmwareversion'

DOMAIN = "niu"
CONF_USERNAME = "username"
CONF_PASSWORD = "password"
CONF_SCOOTER_ID = "scooter_id"
CONF_AUTH = "conf_auth"
CONF_SENSORS = "sensors_selected"

DEFAULT_SCOOTER_ID = 0

SENSOR_TYPE_BAT = "BAT"
SENSOR_TYPE_BAT2 = "BAT2"
SENSOR_TYPE_MOTO = "MOTO"
SENSOR_TYPE_DIST = "DIST"
SENSOR_TYPE_OVERALL = "TOTAL"
SENSOR_TYPE_POS = "POSITION"
# SENSOR_TYPE_SYSTEM = 'SYSTEM'
SENSOR_TYPE_TRACK = "TRACK"

AVAILABLE_SENSORS = [
    "BatteryChargeA",
    "BatteryChargeB",
    "Isconnected",
    "IsconnectedB",
    "TimesCharged",
    "TimesChargedB",
    "temperatureDesc",
    "temperatureDescB",
    "Temperature",
    "TemperatureB",
    "BatteryGradeA",
    "BatteryGradeB",
    "CurrentSpeed",
    "ScooterConnected",
    "IsCharging",
    "IsLocked",
    "TimeLeft",
    "EstimatedMileage",
    "centreCtrlBatt",
    "HDOP",
    "Longitude",
    "Latitude",
    "Distance",
    "RidingTime",
    "totalMileage",
    "DaysInUse",
    "LastTrackStartTime",
    "LastTrackEndTime",
    "LastTrackDistance",
    "LastTrackAverageSpeed",
    "LastTrackRidingtime",
    "LastTrackThumb",
]
SENSOR_TYPES = {
    "BatteryChargeA": [
        "battery_charge_a",
        "%",
        "batteryCharging",
        SENSOR_TYPE_BAT,
        "battery",
        "",
    ],
    "BatteryChargeB": [
        "battery_charge_b",
        "%",
        "batteryCharging",
        SENSOR_TYPE_BAT2,
        "battery",
        "",
    ],
    "Isconnected": [
        "is_connected",
        "",
        "isConnected",
        SENSOR_TYPE_BAT,
        "none",
        "mdi:battery-check",
    ],
    "IsconnectedB": [
        "is_connected_b",
        "",
        "isConnected",
        SENSOR_TYPE_BAT2,
        "none",
        "mdi:battery-check",
    ],
    "TimesCharged": [
        "times_charged",
        "x",
        "chargedTimes",
        SENSOR_TYPE_BAT,
        "none",
        "mdi:counter",
    ],
    "TimesChargedB": [
        "times_charged_b",
        "x",
        "chargedTimes",
        SENSOR_TYPE_BAT2,
        "none",
        "mdi:counter",
    ],
    "temperatureDesc": [
        "temp_descr",
        "",
        "temperatureDesc",
        SENSOR_TYPE_BAT,
        "none",
        "mdi:thermometer-lines",
    ],
    "temperatureDescB": [
        "temp_descr_b",
        "",
        "temperatureDesc",
        SENSOR_TYPE_BAT2,
        "none",
        "mdi:thermometer-lines",
    ],
    "Temperature": [
        "temperature",
        "°C",
        "temperature",
        SENSOR_TYPE_BAT,
        "temperature",
        "mdi:thermometer",
    ],
    "TemperatureB": [
        "temperature_b",
        "°C",
        "temperature",
        SENSOR_TYPE_BAT2,
        "temperature",
        "mdi:thermometer",
    ],
    "BatteryGradeA": [
        "battery_grade_a",
        "%",
        "gradeBattery",
        SENSOR_TYPE_BAT,
        "none",
        "mdi:battery-heart-variant",
    ],
    "BatteryGradeB": [
        "battery_grade_b",
        "%",
        "gradeBattery",
        SENSOR_TYPE_BAT2,
        "none",
        "mdi:battery-heart-variant",
    ],
    "CurrentSpeed": [
        "current_speed",
        "km/h",
        "nowSpeed",
        SENSOR_TYPE_MOTO,
        "none",
        "mdi:speedometer",
    ],
    "ScooterConnected": [
        "scooter_connected",
        "",
        "isConnected",
        SENSOR_TYPE_MOTO,
        "none",
        "mdi:signal",
    ],
    "IsCharging": [
        "is_charging",
        "",
        "isCharging",
        SENSOR_TYPE_MOTO,
        "none",
        "mdi:battery-charging",
    ],
    "IsLocked": ["is_locked", "", "lockStatus", SENSOR_TYPE_MOTO, "none", "mdi:lock"],
    "TimeLeft": [
        "time_left",
        "h",
        "leftTime",
        SENSOR_TYPE_MOTO,
        "none",
        "mdi:battery-clock",
    ],
    "EstimatedMileage": [
        "estimated_mileage",
        "km",
        "estimatedMileage",
        SENSOR_TYPE_MOTO,
        "none",
        "mdi:map-marker-distance",
    ],
    "centreCtrlBatt": [
        "centre_ctrl_batt",
        "%",
        "centreCtrlBattery",
        SENSOR_TYPE_MOTO,
        "battery",
        "mdi:car-battery",
    ],
    "HDOP": ["hdp", "", "hdop", SENSOR_TYPE_MOTO, "none", "mdi:crosshairs-gps"],
    "Longitude": ["long", "", "lng", SENSOR_TYPE_POS, "none", "mdi:longitude"],
    "Latitude": ["lat", "", "lat", SENSOR_TYPE_POS, "none", "mdi:latitude"],
    "Distance": [
        "distance",
        "m",
        "distance",
        SENSOR_TYPE_DIST,
        "none",
        "mdi:map-marker-distance",
    ],
    "RidingTime": [
        "riding_time",
        "s",
        "ridingTime",
        SENSOR_TYPE_DIST,
        "none",
        "mdi:map-clock",
    ],
    "totalMileage": [
        "total_mileage",
        "km",
        "totalMileage",
        SENSOR_TYPE_OVERALL,
        "none",
        "mdi:road-variant",
    ],
    "DaysInUse": [
        "bind_days_count",
        "days",
        "bindDaysCount",
        SENSOR_TYPE_OVERALL,
        "none",
        "mdi:calendar-today",
    ],
    "LastTrackStartTime": [
        "last_track_start_time",
        "",
        "startTime",
        SENSOR_TYPE_TRACK,
        "none",
        "mdi:clock-start",
    ],
    "LastTrackEndTime": [
        "last_track_end_time",
        "",
        "endTime",
        SENSOR_TYPE_TRACK,
        "none",
        "mdi:clock-end",
    ],
    "LastTrackDistance": [
        "last_track_distance",
        "m",
        "distance",
        SENSOR_TYPE_TRACK,
        "none",
        "mdi:map-marker-distance",
    ],
    "LastTrackAverageSpeed": [
        "last_track_average_speed",
        "km/h",
        "avespeed",
        SENSOR_TYPE_TRACK,
        "none",
        "mdi:speedometer-medium",
    ],
    "LastTrackRidingtime": [
        "last_track_riding_time",
        "",
        "ridingtime",
        SENSOR_TYPE_TRACK,
        "none",
        "mdi:timelapse",
    ],
    "LastTrackThumb": [
        "last_track_thumb",
        "",
        "track_thumb",
        SENSOR_TYPE_TRACK,
        "none",
        "mdi:map",
    ],
}

# Names stored by releases before dual-battery support was introduced. Keep
# their original entity-id suffixes so existing dashboards and history survive
# a reload, while reusing the current primary-battery definitions.
SENSOR_TYPES["BatteryCharge"] = [
    "battery_charge",
    *SENSOR_TYPES["BatteryChargeA"][1:],
]
SENSOR_TYPES["BatteryGrade"] = [
    "battery_grade",
    *SENSOR_TYPES["BatteryGradeA"][1:],
]

# Home Assistant looks a picker option up as
# selector.sensors.options.<option value>, and a translation key has to be a
# slug, so the picker offers the sensor ids. The selection is stored under the
# names above, which releases before translations already wrote to disk.
SENSOR_SLUGS = [SENSOR_TYPES[sensor][0] for sensor in AVAILABLE_SENSORS]
SENSOR_KEYS_BY_SLUG = {SENSOR_TYPES[sensor][0]: sensor for sensor in AVAILABLE_SENSORS}


def sensor_keys_from_slugs(slugs: list[str]) -> list[str]:
    """Turn picker values back into SENSOR_TYPES keys."""
    return [SENSOR_KEYS_BY_SLUG.get(slug, slug) for slug in slugs]
