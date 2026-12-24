# Room Occupancy Detection

Can cheap sensors tell whether a room is occupied, so lights can be switched off?

**Data:** UCI Occupancy Detection
**Method:** Logistic regression, CO2 change feature, 0.2 threshold, 5-reading hold

| Test set | Occupied missed | Empty wasted |
|---|---|---|
| test1 (used for tuning) | 2.0% | 12.0% |
| test2 (later period) | 6.3% | 51.6% |

## Findings
- Light alone scored highest (F1 0.97), but may be detecting the lamp itself.
- The temperature and CO2 model did not generalise well: CO2 levels
  for empty and occupied rooms were much closer in test2.

## Limitations
- One room, a short time span.
- test2 was looked at during development, so it is not a fully unseen test.

![Sensor readings over time](https://github.com/user-attachments/assets/1eda8250-b07a-4650-958a-711722b4fe0b)

![CO2 by occupancy: empty and occupied readings overlap far more in test2](https://github.com/user-attachments/assets/0df38d8e-8125-4b07-bc33-aebaa2bbe85e)

![Threshold trade-off on test1: occupied missed vs empty wasted](https://github.com/user-attachments/assets/ee4828ee-ed28-490f-9af1-02e0687f808a)
