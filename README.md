# NIU Home Assistant integration

This custom component integrates compatible NIU vehicles with Home Assistant.

Now this integration is _asynchronous_ and it is easy installable via config flow.

## Changes:
* It automatically creates a NIU device so its sensors and camera are grouped together.
![auto device](images/niu_integration_device.png)
* If you select the Last track sensor automatically it will create a camera integration, with the rendered image of your last track.
![last track camera](images/niu_integration_camera.png)

With the thanks to pikka97 !!!

## Setup
1. In Home Assistant's settings under "device and services" click on the "Add integration" button.
2. Search for "NIU" and click on it.
3. Enter your NIU account credentials and select the sensors you want to add.
![config flow](images/config_flow_niu_integration.png)
4. Enjoy your new NIU integration :-)

## Sensors

Names below are the English ones; Home Assistant shows them in the language set
in each user's profile, in the sensor picker too. The "Key" column is the name
`SENSOR_TYPES` uses and the config entry stores.

### Battery compartments — NIU `battery_info`

| Name | Key | Unit | What it reports |
| --- | --- | --- | --- |
| Battery A charge | `BatteryChargeA` | % | Charge level of the pack in compartment A |
| Battery B charge | `BatteryChargeB` | % | Charge level of the pack in compartment B |
| Battery A fitted | `Isconnected` | | Whether a pack is present in compartment A. This is about the compartment, not about any network connection |
| Battery B fitted | `IsconnectedB` | | Whether a pack is present in compartment B |
| Battery A charge cycles | `TimesCharged` | x | Charge cycles counted for compartment A |
| Battery B charge cycles | `TimesChargedB` | x | Charge cycles counted for compartment B |
| Battery A temperature | `Temperature` | °C | |
| Battery B temperature | `TemperatureB` | °C | |
| Battery A temperature status | `temperatureDesc` | | NIU's own wording, for example `normal` |
| Battery B temperature status | `temperatureDescB` | | NIU's own wording, for example `normal` |
| Battery A health | `BatteryGradeA` | % | Remaining capacity compared with a new pack |
| Battery B health | `BatteryGradeB` | % | Remaining capacity compared with a new pack |

Not every NIU has two battery compartments. On a vehicle that reports only one,
the compartment B sensors stay `unavailable` rather than repeating compartment
A's readings, so an unused compartment never looks like a second pack. On a
vehicle with two compartments, "Battery B fitted" is what tells you whether a
pack is in the second slot: charge and health are often identical for two packs
that are charged together, while temperature and charge cycles differ per pack.

### Vehicle status — NIU `index_info`

| Name | Key | Unit | What it reports |
| --- | --- | --- | --- |
| Vehicle online | `ScooterConnected` | | Whether the vehicle is reachable over the mobile network |
| Charging | `IsCharging` | | Whether the vehicle is charging right now |
| Locked | `IsLocked` | | Lock state reported by the vehicle |
| Current speed | `CurrentSpeed` | km/h | |
| Estimated range | `EstimatedMileage` | km | Range NIU estimates for the current charge |
| Charging time remaining | `TimeLeft` | h | Time NIU estimates to finish charging |
| Control unit battery | `centreCtrlBatt` | % | Charge of the battery powering the control unit |
| GPS accuracy (HDOP) | `HDOP` | | Horizontal dilution of precision; lower is better |
| Latitude, Longitude | `Latitude`, `Longitude` | | Last position reported by the vehicle |
| Current trip distance | `Distance` | m | Trip in progress, or the most recent one |
| Current trip riding time | `RidingTime` | s | Trip in progress, or the most recent one |

### Trip history — NIU `track list`

| Name | Key | Unit | What it reports |
| --- | --- | --- | --- |
| Last trip start | `LastTrackStartTime` | | |
| Last trip end | `LastTrackEndTime` | | |
| Last trip distance | `LastTrackDistance` | m | |
| Last trip average speed | `LastTrackAverageSpeed` | km/h | |
| Last trip riding time | `LastTrackRidingtime` | | |
| Last trip map | `LastTrackThumb` | | Camera entity showing the map NIU renders for the trip |

The trip-history sensors describe the last completed trip recorded by NIU, while
the two "current trip" sensors above follow the trip in progress.

### Account totals — NIU `overallTally`

| Name | Key | Unit | What it reports |
| --- | --- | --- | --- |
| Total distance | `totalMileage` | km | Lifetime distance of the vehicle |
| Days in use | `DaysInUse` | days | Days since the vehicle was linked to the account |

## Languages

Entity names, the config flow and the sensor picker are translated by Home
Assistant, which follows the language set in each user's profile and falls back
to English for anything it cannot find.

Shipped languages: English, Italian, German, Dutch, Spanish, French.

To add a language, copy `custom_components/niu/translations/en.json` to
`custom_components/niu/translations/<language code>.json`, translate the values
(leave every key untouched) and run the test suite:

```bash
python -m unittest discover -s tests/unit -p "test_*.py"
```

`tests/unit/test_translations.py` fails if a language is missing a string, if a
sensor has no name, if the sensor picker does not cover every selectable sensor,
or if a key is not lower-case snake case — hassfest rejects any other spelling.

## Known bugs

some people had problems with this version please take the latest 1.o  versions
See https://github.com/marcelwestrahome/home-assistant-niu-component repository
