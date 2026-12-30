const int ledPin = 8;
const int buzzerPin = 9;

bool alarmActive = false;
unsigned long previousMillis = 0;
bool ledState = false;

void setup() {
  pinMode(ledPin, OUTPUT);
  pinMode(buzzerPin, OUTPUT);

  digitalWrite(ledPin, LOW);
  noTone(buzzerPin);

  Serial.begin(9600);
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();

    if (command == '1') {
      alarmActive = true;
      tone(buzzerPin, 2000);
    }

    if (command == '0') {
      alarmActive = false;
      digitalWrite(ledPin, LOW);
      noTone(buzzerPin);
      ledState = false;
    }
  }

  if (alarmActive && millis() - previousMillis >= 300) {
    previousMillis = millis();
    ledState = !ledState;
    digitalWrite(ledPin, ledState);
  }
}