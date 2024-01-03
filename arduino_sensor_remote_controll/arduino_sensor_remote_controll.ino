#define L_LED 44
#define R_LED 6

#define TRIG 25
#define ECHO A0

#define BUZZER_PIN 24

String cmd;
/*
명령어 
LH, LL, RH, RL (LED, 방향지시등)
Buzzer (Buzzer, 경적)
SpeedUp, SpeedDown (Motor, 속도 제어)
STOP (Motor, 정지)
Distance (UltraWave, 거리측정)
*/

void LED_ONOFF(String state);


void setup() {

    Serial.begin(115200);

    pinMode(L_LED, OUTPUT);
    pinMode(R_LED, OUTPUT);

    pinMode(TRIG, OUTPUT);
    pinMode(ECHO, INPUT);

    pinMode(BUZZER_PIN, OUTPUT);

    digitalWrite(L_LED, LOW);
    digitalWrite(R_LED, LOW);
}


void loop() {

    if (Serial.available() > 0)
    {
        cmd = Serial.readString();
    }

    if (cmd == "Buzzer")
    {
        tone(BUZZER_PIN, 1000);
        delay(100);
        noTone(BUZZER_PIN);
    }

    else 
    {
        LED_ONOFF(cmd);
    }

    cmd = "";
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

            delay(500);

            digitalWrite(L_LED, LOW);
            digitalWrite(R_LED, LOW);

            delay(500);
        }
    }
}
