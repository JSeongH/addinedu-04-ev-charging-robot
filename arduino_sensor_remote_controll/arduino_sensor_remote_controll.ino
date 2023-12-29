#define L_LED 44
#define R_LED 6

String led_cmd;

void LED_ONOFF(String state);


void setup() {

    Serial.begin(115200);

    pinMode(L_LED, OUTPUT);
    pinMode(R_LED, OUTPUT);

    digitalWrite(L_LED, LOW);
    digitalWrite(R_LED, LOW);
}


void loop() {

    if (Serial.available() > 0)
    {
        led_cmd = Serial.readString();
        LED_ONOFF(led_cmd);
    }
}

// LED 제어
void LED_ONOFF(String state)
{
    if (state == "LH")
    {
        digitalWrite(L_LED, HIGH);
        digitalWrite(R_LED, LOW);
    }

    else if (state == "LL")
    {
        digitalWrite(L_LED, LOW);
        Serial.println(2);
    }

    else if (state == "RH")
    {
        digitalWrite(R_LED, HIGH);
        digitalWrite(L_LED, LOW);
    }

    else if (state == "RL")
    {
        digitalWrite(R_LED, LOW);
    }
    // 비상시 양측 LED 깜빡임
    else if (state == "WARN")
    {
        while (state != "END")
        {
            state = Serial.readString();
            digitalWrite(L_LED, HIGH);
            digitalWrite(R_LED, HIGH);

            delay(1000);

            digitalWrite(L_LED, LOW);
            digitalWrite(R_LED, LOW);

            delay(1000);
        }
    }
}
