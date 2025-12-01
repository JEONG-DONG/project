# IoT 온도 센서 데이터 수집 시스템

파이썬으로 작성된 IoT 온도 센서 데이터 수집 및 저장 시스템입니다.

## 주요 기능

- 🌡️ **온도 및 습도 데이터 수집**: 실시간으로 센서 데이터 수집
- 📊 **데이터 저장**: CSV 및 JSON 형식으로 자동 저장
- 🎮 **시뮬레이션 모드**: 실제 하드웨어 없이도 테스트 가능
- 🔌 **하드웨어 지원**: DHT22 센서 지원 (라즈베리파이)
- ⏱️ **설정 가능한 샘플링**: 원하는 간격으로 데이터 수집
- 📁 **자동 파일 관리**: 타임스탬프와 함께 데이터 자동 저장

## 시스템 요구사항

### 기본 실행 (시뮬레이션 모드)
- Python 3.7 이상
- 표준 라이브러리만 사용 (추가 설치 불필요)

### 하드웨어 모드 (실제 센서 사용)
- 라즈베리파이 (3/4/Zero 등)
- DHT11 또는 DHT22 온도/습도 센서
- Python 3.7 이상
- Adafruit 라이브러리

## 설치 방법

### 1. 기본 설치 (시뮬레이션 모드)

```bash
# 저장소 클론 또는 파일 다운로드
git clone <repository-url>
cd project

# 스크립트 실행 권한 부여
chmod +x iot_temperature_sensor.py

# 바로 실행 가능 (추가 패키지 불필요)
python3 iot_temperature_sensor.py
```

### 2. 하드웨어 모드 설치 (라즈베리파이)

```bash
# 필수 패키지 설치
pip3 install -r requirements.txt

# 또는 개별 설치
pip3 install adafruit-circuitpython-dht
pip3 install adafruit-blinka
```

## 사용 방법

### 기본 실행

```bash
python3 iot_temperature_sensor.py
```

실행 후 대화형으로 다음 항목을 설정할 수 있습니다:
- 센서 ID
- 모드 (시뮬레이션/하드웨어)
- 샘플링 간격 (초)
- 수집 기간 (초, 무한 수집 가능)

### 시뮬레이션 모드 예시

```bash
$ python3 iot_temperature_sensor.py

============================================================
IoT 온도 센서 데이터 수집 시스템
============================================================
센서 ID를 입력하세요 (기본값: SENSOR_001): TEMP_ROOM_01
모드를 선택하세요 [1: 시뮬레이션, 2: 하드웨어] (기본값: 1): 1
샘플링 간격(초)을 입력하세요 (기본값: 5): 3
수집 기간(초)을 입력하세요 (무한: 엔터): 60

🚀 온도 센서 데이터 수집 시작
센서 ID: TEMP_ROOM_01
모드: simulation
샘플링 간격: 3초
데이터 저장 위치: temperature_data_TEMP_ROOM_01.csv
종료하려면 Ctrl+C를 누르세요.

==================================================
센서 ID: TEMP_ROOM_01
시간: 2025-12-01T10:30:00.123456
🌡️  온도: 23.45°C
💧 습도: 55.32%
모드: simulation
==================================================
```

### Python 코드에서 직접 사용

```python
from iot_temperature_sensor import TemperatureSensor

# 센서 객체 생성
sensor = TemperatureSensor(sensor_id="SENSOR_001", mode="simulation")

# 한 번 읽기
data = sensor.read_temperature()
print(f"온도: {data['temperature']}°C")

# 5초 간격으로 60초 동안 데이터 수집
sensor.collect_data(interval=5, duration=60)

# 무한 수집 (Ctrl+C로 종료)
sensor.collect_data(interval=10)
```

## 하드웨어 연결 (DHT22 센서)

### 라즈베리파이 GPIO 연결

```
DHT22 센서          라즈베리파이
-----------         ------------
VCC (Pin 1)    -->  3.3V (Pin 1)
DATA (Pin 2)   -->  GPIO 4 (Pin 7)
GND (Pin 4)    -->  GND (Pin 6)
```

### 회로도

```
  DHT22
  ┌─────┐
  │  1  │ --> 3.3V
  │  2  │ --> GPIO 4 (+ 10kΩ 풀업 저항)
  │  3  │ (사용 안 함)
  │  4  │ --> GND
  └─────┘
```

**참고**: DATA 핀과 VCC 사이에 10kΩ 풀업 저항 연결 권장

## 데이터 출력 형식

### CSV 파일 (temperature_data_*.csv)

```csv
timestamp,sensor_id,temperature_celsius,humidity_percent,mode
2025-12-01T10:30:00.123456,SENSOR_001,23.45,55.32,simulation
2025-12-01T10:30:05.234567,SENSOR_001,23.67,54.89,simulation
```

### JSON 로그 (sensor_log_*.json)

```json
[
  {
    "timestamp": "2025-12-01T10:30:00.123456",
    "sensor_id": "SENSOR_001",
    "temperature": 23.45,
    "humidity": 55.32,
    "mode": "simulation"
  }
]
```

## 주요 클래스 및 메서드

### TemperatureSensor 클래스

```python
class TemperatureSensor:
    def __init__(self, sensor_id: str, mode: str)
    def read_temperature(self) -> Dict[str, Any]
    def save_data(self, data: Dict[str, Any])
    def display_data(self, data: Dict[str, Any])
    def collect_data(self, interval: int, duration: Optional[int])
```

## 문제 해결

### 하드웨어 모드에서 센서를 찾을 수 없음

```
⚠ DHT 라이브러리가 없습니다. 시뮬레이션 모드로 전환합니다.
```

**해결 방법**:
```bash
pip3 install adafruit-circuitpython-dht adafruit-blinka
```

### GPIO 권한 오류

```
RuntimeError: Failed to open /dev/gpiomem
```

**해결 방법**:
```bash
# sudo로 실행
sudo python3 iot_temperature_sensor.py

# 또는 사용자를 gpio 그룹에 추가
sudo usermod -a -G gpio $USER
```

### 센서 읽기 오류

```
⚠ 센서 읽기 오류: Checksum did not validate
```

**해결 방법**:
- 센서 연결 상태 확인
- 풀업 저항(10kΩ) 확인
- 센서 전원 재연결
- 다른 GPIO 핀 시도

## 활용 예시

### 1. 실시간 모니터링

```bash
# 5초마다 데이터 수집 (무한)
python3 iot_temperature_sensor.py
```

### 2. 단기간 데이터 수집

```bash
# 10초마다 1시간 동안 수집
# 실행 후 입력: interval=10, duration=3600
python3 iot_temperature_sensor.py
```

### 3. 여러 센서 동시 실행

```bash
# 터미널 1
python3 iot_temperature_sensor.py  # SENSOR_001

# 터미널 2
python3 iot_temperature_sensor.py  # SENSOR_002
```

## 데이터 분석

수집된 CSV 데이터는 pandas로 쉽게 분석할 수 있습니다:

```python
import pandas as pd
import matplotlib.pyplot as plt

# 데이터 로드
df = pd.read_csv('temperature_data_SENSOR_001.csv')
df['timestamp'] = pd.to_datetime(df['timestamp'])

# 통계
print(df['temperature_celsius'].describe())

# 그래프
plt.figure(figsize=(12, 6))
plt.plot(df['timestamp'], df['temperature_celsius'])
plt.xlabel('시간')
plt.ylabel('온도 (°C)')
plt.title('온도 변화 추이')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

## 라이선스

이 프로젝트는 자유롭게 사용 가능합니다.

## 기여

버그 리포트나 기능 제안은 이슈로 등록해주세요.

## 참고 자료

- [Adafruit DHT 센서 가이드](https://learn.adafruit.com/dht)
- [라즈베리파이 GPIO](https://www.raspberrypi.org/documentation/usage/gpio/)
- [Python CSV 모듈](https://docs.python.org/3/library/csv.html)
