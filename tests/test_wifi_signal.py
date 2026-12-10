"""Testes do sensor de intensidade do sinal Wi-Fi."""

from types import SimpleNamespace
from unittest import TestCase

from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import EntityCategory

from custom_components.rinnai.const import SENSORS, SENSORS_BUS_ARRAY
from custom_components.rinnai.sensor import RinnaiHeaterSensor


class TestWifiSignal(TestCase):
    def test_rssi_in_dbm(self):
        """Mantém o valor de RSSI recebido e a identidade do sensor."""
        description = next(sensor for sensor in SENSORS if sensor.name == "wifi_signal")
        heater = SimpleNamespace(_serial="fixture", data={"wifi_signal": "-65"})
        entity = RinnaiHeaterSensor(heater, description)

        self.assertEqual(SENSORS_BUS_ARRAY["wifi_signal"], 37)
        self.assertEqual(entity.unique_id, "fixture_wifi_signal")
        self.assertEqual(entity.translation_key, "wifi_signal")
        self.assertEqual(entity.entity_category, EntityCategory.DIAGNOSTIC)
        self.assertEqual(entity.device_class, SensorDeviceClass.SIGNAL_STRENGTH)
        self.assertEqual(entity.state_class, SensorStateClass.MEASUREMENT)
        self.assertEqual(entity.state, -65)
        self.assertEqual(entity.native_unit_of_measurement, "dBm")
