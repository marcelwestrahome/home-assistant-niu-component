ACCOUNT_BASE_URL = "https://account-fk.niu.com"
LOGIN_URI = "/v3/api/oauth2/token"
API_BASE_URL = "https://app-api-fk.niu.com"
MOTOR_BATTERY_API_URI = "/v3/motor_data/battery_info"
MOTOR_INDEX_API_URI = "/v5/scooter/motor_data/index_info"
MOTOINFO_LIST_API_URI = "/v5/scooter/list"
MOTOINFO_ALL_API_URI = "/motoinfo/overallTally"
TRACK_LIST_API_URI = "/v5/track/list/v2"
TIRE_GAUGE_STATUS_API_URI = "/v5/tire_gauge/status"
# FIRMWARE_BAS_URL = '/motorota/getfirmwareversion'

DOMAIN = "niu"
CONF_USERNAME = "username"
CONF_PASSWORD = "password"
CONF_SCOOTER_ID = "scooter_id"
CONF_VEHICLE = "vehicle"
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
SENSOR_TYPE_TPMS = "TPMS"

AVAILABLE_SENSORS = [
    "BatteryChargeA",
    "BatteryChargeB",
    "Isconnected",
    "TimesCharged",
    "temperatureDesc",
    "Temperature",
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
    "TirePressureFront",
    "TirePressureRear",
    "TireTemperatureFront",
    "TireTemperatureRear",
    "TireLastUpdateFront",
    "TireLastUpdateRear",
]
# Optional TPMS hardware adds a cloud request per polling cycle. Keep all TPMS
# entities opt-in until a vehicle reports the accessory and the user selects it.
TPMS_SENSORS = [sensor for sensor in AVAILABLE_SENSORS if sensor.startswith("Tire")]
DEFAULT_SENSORS = [sensor for sensor in AVAILABLE_SENSORS if sensor not in TPMS_SENSORS]
CONF_TPMS_SENSORS = "tpms_sensors"
SENSOR_TYPES = {
    "BatteryChargeA": [
        "battery_charge_a",
        "%",
        "batteryCharging",
        SENSOR_TYPE_BAT,
        "battery",
        "mdi:battery-charging-50",
    ],
    "BatteryChargeB": [
        "battery_charge_b",
        "%",
        "batteryCharging",
        SENSOR_TYPE_BAT2,
        "battery",
        "mdi:battery-charging-50",
    ],
    "Isconnected": [
        "is_connected",
        "",
        "isConnected",
        SENSOR_TYPE_BAT,
        "connectivity",
        "mdi:connection",
    ],
    "TimesCharged": [
        "times_charged",
        "x",
        "chargedTimes",
        SENSOR_TYPE_BAT,
        "none",
        "mdi:battery-charging-wireless",
    ],
    "temperatureDesc": [
        "temp_descr",
        "",
        "temperatureDesc",
        SENSOR_TYPE_BAT,
        "none",
        "mdi:thermometer-alert",
    ],
    "Temperature": [
        "temperature",
        "°C",
        "temperature",
        SENSOR_TYPE_BAT,
        "temperature",
        "mdi:thermometer",
    ],
    "BatteryGradeA": [
        "battery_grade_a",
        "%",
        "gradeBattery",
        SENSOR_TYPE_BAT,
        "battery",
        "mdi:car-battery",
    ],
    "BatteryGradeB": [
        "battery_grade_b",
        "%",
        "gradeBattery",
        SENSOR_TYPE_BAT2,
        "battery",
        "mdi:car-battery",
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
        "connectivity",
        "mdi:motorbike-electric",
    ],
    "IsCharging": [
        "is_charging",
        "",
        "isCharging",
        SENSOR_TYPE_MOTO,
        "none",
        "mdi:battery-charging",
    ],
    "IsLocked": ["is_locked", "", "lockStatus", SENSOR_TYPE_MOTO, "lock", "mdi:lock"],
    "TimeLeft": [
        "time_left",
        "h",
        "leftTime",
        SENSOR_TYPE_MOTO,
        "none",
        "mdi:av-timer",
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
        "mdi:car-cruise-control",
    ],
    "HDOP": ["hdp", "", "hdop", SENSOR_TYPE_MOTO, "none", "mdi:map-marker"],
    "Longitude": ["long", "", "lng", SENSOR_TYPE_POS, "none", "mdi:map-marker"],
    "Latitude": ["lat", "", "lat", SENSOR_TYPE_POS, "none", "mdi:map-marker"],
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
        "mdi:map-marker-distance",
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
        "mdi:speedometer",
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
    "TirePressureFront": [
        "tire_pressure_front", "bar", "front_pressure", SENSOR_TYPE_TPMS,
        "pressure", "mdi:car-tire-alert",
    ],
    "TirePressureRear": [
        "tire_pressure_rear", "bar", "rear_pressure", SENSOR_TYPE_TPMS,
        "pressure", "mdi:car-tire-alert",
    ],
    "TireTemperatureFront": [
        "tire_temperature_front", "°C", "front_temperature", SENSOR_TYPE_TPMS,
        "temperature", "mdi:thermometer",
    ],
    "TireTemperatureRear": [
        "tire_temperature_rear", "°C", "rear_temperature", SENSOR_TYPE_TPMS,
        "temperature", "mdi:thermometer",
    ],
    "TireLastUpdateFront": [
        "tire_last_update_front", "", "front_timestamp", SENSOR_TYPE_TPMS,
        "timestamp", "mdi:clock-outline",
    ],
    "TireLastUpdateRear": [
        "tire_last_update_rear", "", "rear_timestamp", SENSOR_TYPE_TPMS,
        "timestamp", "mdi:clock-outline",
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


def selected_sensors(entry):
    """Preserve configured sensors and apply only the optional TPMS selection."""
    original = entry.data.get(CONF_AUTH, {}).get(CONF_SENSORS, [])
    options = getattr(entry, "options", {})
    if CONF_TPMS_SENSORS not in options:
        return list(original)
    selected_tpms = options[CONF_TPMS_SENSORS]
    return [sensor for sensor in original if sensor not in TPMS_SENSORS] + [
        sensor for sensor in TPMS_SENSORS if sensor in selected_tpms
    ]
