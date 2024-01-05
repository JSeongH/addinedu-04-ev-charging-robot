#include <Encoder.h>
#include <ArduPID.h>

#define L_MOTOR_IN1 10
#define L_MOTOR_IN2 11
#define L_MOTOR_PWM 12

#define R_MOTOR_IN1 7
#define R_MOTOR_IN2 8
#define R_MOTOR_PWM 13

#define MOTOR_STBY 9

#define L_ENC_A 2
#define L_ENC_B 22
#define R_ENC_A 3
#define R_ENC_B 23

#define L_LED 44
#define R_LED 6

#define TRIG 25
#define ECHO A0

#define BUZZER_PIN 24


int default_motor_speed = 60;

unsigned long duration;
unsigned long distance;

unsigned long prev_time = 0;
unsigned long buzzer_prev_time = 0;


void setup() {

    Serial.begin(115200);

    pinMode(L_MOTOR_IN1, OUTPUT);
    pinMode(L_MOTOR_IN2, OUTPUT);
    pinMode(R_MOTOR_IN1, OUTPUT);
    pinMode(R_MOTOR_IN2, OUTPUT);

    pinMode(MOTOR_STBY, OUTPUT);
    digitalWrite(MOTOR_STBY, 1);

    pinMode(L_LED, OUTPUT);
    pinMode(R_LED, OUTPUT);
    
    pinMode(TRIG, OUTPUT);
    pinMode(ECHO, INPUT);

    pinMode(BUZZER_PIN, OUTPUT);

    digitalWrite(L_LED, LOW);
    digitalWrite(R_LED, LOW);
}


char KeyboardReader()
{
    char c = '\0';

    if (Serial.available() > 0)
    {
        c = (char)Serial.read();
    }

    return c;
}


void loop() 
{
    unsigned long curr_time = millis();
    analogWrite(R_MOTOR_PWM, default_motor_speed);
    analogWrite(L_MOTOR_PWM, default_motor_speed);

    

    char c = KeyboardReader();


    switch (c)
    {
        // 전진
        case 'w':
            digitalWrite(L_MOTOR_IN1, 0);
            digitalWrite(L_MOTOR_IN2, 1);

            digitalWrite(R_MOTOR_IN1, 1);
            digitalWrite(R_MOTOR_IN2, 0);
            break;

        // 후진
        case 's':
            digitalWrite(L_MOTOR_IN1, 1);
            digitalWrite(L_MOTOR_IN2, 0);

            digitalWrite(R_MOTOR_IN1, 0);
            digitalWrite(R_MOTOR_IN2, 1);
            break;

        // 좌회전
        case 'a':
            analogWrite(L_MOTOR_PWM, default_motor_speed / 2);
            break;

        // 우회전
        case 'd':
            analogWrite(R_MOTOR_PWM, default_motor_speed / 2);
            break;

        // 좌향등 ON
        case 'j':
            digitalWrite(L_LED, HIGH);
            digitalWrite(R_LED, LOW);
            break;

        // 우향등 OFF
        case 'l':
            digitalWrite(R_LED, HIGH);
            digitalWrite(L_LED, LOW);
            break;

        // 방향지시등 OFF
        case 'k':
            digitalWrite(L_LED, LOW);
            digitalWrite(R_LED, LOW);
            break;

        // 비상등 (수정 필요 쓰레드 구현해서 따로 동작하도록 해야할 듯.)
        case ';':
            int diff_time = curr_time - prev_time;

            digitalWrite(L_LED, HIGH);
            digitalWrite(R_LED, HIGH);

            if (diff_time >= 300)
            {
                digitalWrite(L_LED, LOW);
                digitalWrite(R_LED, LOW);
                prev_time = curr_time;
            }
            break;


        // 모터 속도 증가
        case 'u':
            default_motor_speed += 10;

            Serial.println(default_motor_speed);

            if (default_motor_speed >= 200)
            {
                default_motor_speed = 200;
            }

            break;

        // 모터 속도 감소
        case 'o':
            default_motor_speed -= 10;

            Serial.println(default_motor_speed);

            if (default_motor_speed <= 0)
            {
                default_motor_speed = 0;
            }
            break;

        // 경적
        case 'i':
            unsigned long buzzer_curr_time = millis();
            tone(BUZZER_PIN, 1000);
            
            if (buzzer_curr_time - buzzer_prev_time >= 50)
            {
               noTone(BUZZER_PIN);
               buzzer_prev_time = buzzer_curr_time;
            }
            break;

        // 거리 측정
        case 'h':
            digitalWrite(TRIG, 0);
            delayMicroseconds(2);
            digitalWrite(TRIG, 1);
            delayMicroseconds(10);
            digitalWrite(TRIG, 0);
            break;

        // 모터 정지
        case 'm':
            digitalWrite(L_MOTOR_IN1, 0);
            digitalWrite(L_MOTOR_IN2, 0);

            digitalWrite(R_MOTOR_IN1, 0);
            digitalWrite(R_MOTOR_IN2, 0);
            break;
    }
}
