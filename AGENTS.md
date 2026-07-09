# 서울 자전거 대여량 대시보드 프로젝트

## 환경
- 파이썬 실행과 패키지 설치는 `python -m pip install ...` 로 한다.
- 분석 라이브러리는 pandas만 사용한다.
- 대시보드는 순수 HTML/CSS/JS + Chart.js(CDN)만 사용한다. npm·빌드도구 금지.

## 데이터 (data/seoul_bike.csv)
- CSV 인코딩은 utf-8이다. cp1252 등 다른 인코딩으로 읽으면 컬럼명의 °, % 기호가
  깨진다(예: Temperature(°C) → Temperature(Â°C)). 반드시 encoding="utf-8"로 읽는다.
- Date 컬럼은 문자열이며 형식은 DD/MM/YYYY 이다. datetime으로 변환해야 한다.
- Functioning Day가 'No'인 행은 Rented Bike Count가 항상 0이다 — 실질적으로
  운영하지 않은 시간이므로 분석에서 제외한다.
- 컬럼명에 (°C), (%), (m/s), (10m), (MJ/m2), (mm), (cm) 같은 단위 표기가 있다.
  코드에서 컬럼을 참조할 때 정확한 표기를 그대로 써야 한다(임의로 줄이거나 바꾸지 않는다).
- 컬럼: Date, Rented Bike Count, Hour, Temperature(°C), Humidity(%),
  Wind speed (m/s), Visibility (10m), Dew point temperature(°C),
  Solar Radiation (MJ/m2), Rainfall(mm), Snowfall (cm), Seasons, Holiday,
  Functioning Day
- 중복행 여부는 확인이 필요하며, 결측치는 파악 단계에서 먼저 개수를 세고 보고한다.

## 규칙
- 모든 분석 코드는 scripts/ 아래 .py 파일로 저장한다 (일회성 계산 금지).
- 정제 로직은 scripts/clean.py 한 곳에만 둔다. load_clean() 함수가 정제된
  DataFrame을 반환하고, 다른 스크립트는 그것을 import 한다.
- 대시보드는 docs/ 아래 정적 파일로만 만든다. 집계 데이터는 docs/data.js 에
  window.DASH_DATA = {...} 형태로 저장한다. fetch로 JSON을 읽지 않는다
  (index.html을 더블클릭해도 열려야 하고, GitHub Pages에서도 그대로 동작해야 함).
- 대시보드의 제목·라벨은 한글로 쓴다.
- 스크립트를 만들면 반드시 실행해서 결과를 보여준다.
- opencode.json 과 API 키·토큰은 절대 git에 커밋하지 않는다.

## Git
- 커밋 전 git status와 git diff로 변경을 확인한다.
- 커밋 메시지는 한글로, 무엇을 왜 했는지 적는다.
