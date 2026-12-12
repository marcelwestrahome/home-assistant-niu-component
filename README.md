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
