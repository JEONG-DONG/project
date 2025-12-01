#!/usr/bin/env python3
"""
IoT Temperature Sensor Data Collection
온도 센서 데이터 수집 및 저장 시스템
"""

import time
import datetime
import csv
import os
import random
import json
from typing import Optional, Dict, Any


class TemperatureSensor:
    """온도 센서 데이터 수집 클래스"""

    def __init__(self, sensor_id: str = "SENSOR_001", mode: str = "simulation"):
        """
        Initialize temperature sensor

        Args:
            sensor_id: 센서 고유 ID
            mode: 'simulation' 또는 'hardware'
        """
        self.sensor_id = sensor_id
        self.mode = mode
        self.data_file = f"temperature_data_{sensor_id}.csv"
        self.log_file = f"sensor_log_{sensor_id}.json"

        # CSV 파일 초기화
        self._initialize_csv()

        # 하드웨어 모드인 경우
        if self.mode == "hardware":
            try:
                import board
                import adafruit_dht
                self.dht_device = adafruit_dht.DHT22(board.D4)
                print(f"✓ DHT22 센서가 GPIO 4번 핀에 연결되었습니다.")
            except ImportError:
                print("⚠ DHT 라이브러리가 없습니다. 시뮬레이션 모드로 전환합니다.")
                self.mode = "simulation"
            except Exception as e:
                print(f"⚠ 센서 초기화 실패: {e}. 시뮬레이션 모드로 전환합니다.")
                self.mode = "simulation"

    def _initialize_csv(self):
        """CSV 파일 초기화 (헤더 추가)"""
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['timestamp', 'sensor_id', 'temperature_celsius',
                               'humidity_percent', 'mode'])
            print(f"✓ 데이터 파일 생성: {self.data_file}")

    def read_temperature(self) -> Optional[Dict[str, Any]]:
        """
        온도 및 습도 데이터 읽기

        Returns:
            dict: {'temperature': float, 'humidity': float, 'timestamp': str}
        """
        timestamp = datetime.datetime.now().isoformat()

        try:
            if self.mode == "simulation":
                # 시뮬레이션: 20~30도 사이의 랜덤 온도
                temperature = round(random.uniform(18.0, 32.0), 2)
                humidity = round(random.uniform(30.0, 70.0), 2)
            else:
                # 하드웨어에서 실제 데이터 읽기
                temperature = round(self.dht_device.temperature, 2)
                humidity = round(self.dht_device.humidity, 2)

            data = {
                'timestamp': timestamp,
                'sensor_id': self.sensor_id,
                'temperature': temperature,
                'humidity': humidity,
                'mode': self.mode
            }

            return data

        except RuntimeError as e:
            print(f"⚠ 센서 읽기 오류: {e}")
            return None
        except Exception as e:
            print(f"⚠ 예상치 못한 오류: {e}")
            return None

    def save_data(self, data: Dict[str, Any]):
        """데이터를 CSV 파일에 저장"""
        if data is None:
            return

        with open(self.data_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                data['timestamp'],
                data['sensor_id'],
                data['temperature'],
                data['humidity'],
                data['mode']
            ])

    def display_data(self, data: Dict[str, Any]):
        """데이터를 화면에 출력"""
        if data is None:
            return

        print(f"\n{'='*50}")
        print(f"센서 ID: {data['sensor_id']}")
        print(f"시간: {data['timestamp']}")
        print(f"🌡️  온도: {data['temperature']}°C")
        print(f"💧 습도: {data['humidity']}%")
        print(f"모드: {data['mode']}")
        print(f"{'='*50}")

    def save_log(self, data: Dict[str, Any]):
        """JSON 형식으로 로그 저장"""
        if data is None:
            return

        logs = []
        if os.path.exists(self.log_file):
            with open(self.log_file, 'r') as f:
                try:
                    logs = json.load(f)
                except json.JSONDecodeError:
                    logs = []

        logs.append(data)

        # 최근 1000개 데이터만 유지
        if len(logs) > 1000:
            logs = logs[-1000:]

        with open(self.log_file, 'w') as f:
            json.dump(logs, f, indent=2, ensure_ascii=False)

    def collect_data(self, interval: int = 5, duration: Optional[int] = None):
        """
        데이터 수집 시작

        Args:
            interval: 샘플링 간격 (초)
            duration: 수집 기간 (초), None이면 무한 수집
        """
        print(f"\n🚀 온도 센서 데이터 수집 시작")
        print(f"센서 ID: {self.sensor_id}")
        print(f"모드: {self.mode}")
        print(f"샘플링 간격: {interval}초")
        print(f"데이터 저장 위치: {self.data_file}")
        print(f"종료하려면 Ctrl+C를 누르세요.\n")

        start_time = time.time()
        sample_count = 0

        try:
            while True:
                # 데이터 읽기
                data = self.read_temperature()

                if data:
                    # 데이터 저장 및 표시
                    self.save_data(data)
                    self.save_log(data)
                    self.display_data(data)
                    sample_count += 1

                # 지속 시간 확인
                if duration and (time.time() - start_time) >= duration:
                    print(f"\n✓ 설정된 수집 시간({duration}초)이 완료되었습니다.")
                    break

                # 대기
                time.sleep(interval)

        except KeyboardInterrupt:
            print(f"\n\n✓ 데이터 수집이 중단되었습니다.")
        finally:
            elapsed_time = time.time() - start_time
            print(f"\n📊 수집 통계:")
            print(f"  - 총 샘플 수: {sample_count}")
            print(f"  - 경과 시간: {elapsed_time:.1f}초")
            print(f"  - 데이터 파일: {self.data_file}")
            print(f"  - 로그 파일: {self.log_file}")

            if self.mode == "hardware":
                try:
                    self.dht_device.exit()
                except:
                    pass


def main():
    """메인 실행 함수"""
    print("="*60)
    print("IoT 온도 센서 데이터 수집 시스템")
    print("="*60)

    # 센서 설정
    sensor_id = input("센서 ID를 입력하세요 (기본값: SENSOR_001): ").strip() or "SENSOR_001"

    mode = input("모드를 선택하세요 [1: 시뮬레이션, 2: 하드웨어] (기본값: 1): ").strip() or "1"
    mode = "simulation" if mode == "1" else "hardware"

    interval = input("샘플링 간격(초)을 입력하세요 (기본값: 5): ").strip()
    interval = int(interval) if interval.isdigit() else 5

    duration = input("수집 기간(초)을 입력하세요 (무한: 엔터): ").strip()
    duration = int(duration) if duration.isdigit() else None

    # 센서 객체 생성 및 데이터 수집 시작
    sensor = TemperatureSensor(sensor_id=sensor_id, mode=mode)
    sensor.collect_data(interval=interval, duration=duration)


if __name__ == "__main__":
    main()
