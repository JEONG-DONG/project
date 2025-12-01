#!/usr/bin/env python3
"""
IoT 온도 센서 사용 예제
간단한 사용법을 보여주는 예제 스크립트
"""

from iot_temperature_sensor import TemperatureSensor
import time


def example_single_reading():
    """예제 1: 단일 센서 읽기"""
    print("\n" + "="*60)
    print("예제 1: 단일 센서 읽기")
    print("="*60)

    sensor = TemperatureSensor(sensor_id="EXAMPLE_01", mode="simulation")
    data = sensor.read_temperature()

    if data:
        print(f"✓ 온도: {data['temperature']}°C")
        print(f"✓ 습도: {data['humidity']}%")
        print(f"✓ 시간: {data['timestamp']}")


def example_multiple_readings():
    """예제 2: 여러 번 읽기"""
    print("\n" + "="*60)
    print("예제 2: 5회 연속 읽기")
    print("="*60)

    sensor = TemperatureSensor(sensor_id="EXAMPLE_02", mode="simulation")

    for i in range(5):
        data = sensor.read_temperature()
        if data:
            print(f"[{i+1}/5] 온도: {data['temperature']}°C, 습도: {data['humidity']}%")
            sensor.save_data(data)
        time.sleep(2)

    print(f"\n✓ 데이터가 {sensor.data_file}에 저장되었습니다.")


def example_timed_collection():
    """예제 3: 시간 제한 데이터 수집"""
    print("\n" + "="*60)
    print("예제 3: 30초간 데이터 수집 (3초 간격)")
    print("="*60)

    sensor = TemperatureSensor(sensor_id="EXAMPLE_03", mode="simulation")
    sensor.collect_data(interval=3, duration=30)


def example_temperature_alert():
    """예제 4: 온도 경고 시스템"""
    print("\n" + "="*60)
    print("예제 4: 온도 경고 시스템 (임계값: 25°C)")
    print("="*60)

    sensor = TemperatureSensor(sensor_id="ALERT_01", mode="simulation")
    threshold = 25.0

    print(f"🔔 {threshold}°C 이상이면 경고가 발생합니다.")
    print("10회 측정 후 종료합니다.\n")

    for i in range(10):
        data = sensor.read_temperature()
        if data:
            temp = data['temperature']
            status = "🚨 경고!" if temp >= threshold else "✓ 정상"
            print(f"[{i+1}/10] 온도: {temp}°C - {status}")
            sensor.save_data(data)

        time.sleep(2)


def example_statistics():
    """예제 5: 통계 정보 수집"""
    print("\n" + "="*60)
    print("예제 5: 온도 통계 (10회 측정)")
    print("="*60)

    sensor = TemperatureSensor(sensor_id="STATS_01", mode="simulation")
    temperatures = []

    for i in range(10):
        data = sensor.read_temperature()
        if data:
            temperatures.append(data['temperature'])
            sensor.save_data(data)
        time.sleep(1)

    if temperatures:
        avg_temp = sum(temperatures) / len(temperatures)
        min_temp = min(temperatures)
        max_temp = max(temperatures)

        print(f"\n📊 통계 결과:")
        print(f"  - 평균 온도: {avg_temp:.2f}°C")
        print(f"  - 최저 온도: {min_temp:.2f}°C")
        print(f"  - 최고 온도: {max_temp:.2f}°C")
        print(f"  - 온도 범위: {max_temp - min_temp:.2f}°C")


def main():
    """메인 실행 함수"""
    print("\n" + "="*60)
    print("IoT 온도 센서 - 사용 예제 모음")
    print("="*60)

    examples = [
        ("1", "단일 센서 읽기", example_single_reading),
        ("2", "여러 번 읽기", example_multiple_readings),
        ("3", "시간 제한 데이터 수집", example_timed_collection),
        ("4", "온도 경고 시스템", example_temperature_alert),
        ("5", "통계 정보 수집", example_statistics),
        ("0", "모든 예제 실행", None),
    ]

    print("\n사용 가능한 예제:")
    for num, desc, _ in examples:
        print(f"  [{num}] {desc}")

    choice = input("\n실행할 예제 번호를 선택하세요: ").strip()

    if choice == "0":
        # 모든 예제 실행
        for num, desc, func in examples[:-1]:  # 마지막 "모든 예제" 제외
            if func:
                func()
                print("\n" + "-"*60)
                time.sleep(2)
    else:
        # 선택한 예제 실행
        for num, desc, func in examples:
            if num == choice and func:
                func()
                break
        else:
            print("⚠ 잘못된 선택입니다.")

    print("\n" + "="*60)
    print("예제 실행 완료!")
    print("="*60)


if __name__ == "__main__":
    main()
