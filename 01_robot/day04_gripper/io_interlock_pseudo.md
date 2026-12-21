반복:
  IF 시작 버튼(DI) == ON AND 안전 상태 == 정상:
      그리퍼 닫기(DO)
      대기 0.5s
      IF Object Detected(DI) == ON:
          상태 LED(DO) = ON
          이송 → 목표 위치 적재
          그리퍼 열기(DO)
          상태 LED(DO) = OFF
      ELSE:                        # 미파지
          경광등(DO) 점멸
          순서 정지
          오류 로그 기록
          # 복구는 강사·운영자 확인 후 외부 버튼으로만 수행
