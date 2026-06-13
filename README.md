# 증상 기반 응급도 분류 모듈

## 담당자

강태우

## 담당 업무

* 네이버 지식인 증상 데이터 수집
* 증상 텍스트 전처리
* 응급 증상 카테고리 구축
* 의심 질환 매핑
* Risk Score 설계
* 응급도 분류 데이터셋 구축
* 응급도 분류 모델 개발

---

## 프로젝트 개요

강원도 맞춤형 응급 및 상시 병원 안내 시스템의 증상 분석 모듈이다.

사용자가 입력한 증상 문장을 기반으로

* 증상군 분류
* 의심 질환 추정
* 응급도 평가

를 수행하기 위한 데이터셋 및 모델을 구축하였다.

---

## 데이터셋

### 1. naver_kin_symptom_cases.csv

네이버 지식인 응급 증상 사례 데이터

컬럼

* case_id
* raw_text
* cleaned_text
* symptom_keywords
* symptom_group
* department
* suspected_disease
* severity_level

---

### 2. triage_rule_dataset.csv

응급의료법 기반 응급 증상 규칙 데이터셋

컬럼

* symptom_group
* question_id
* question
* answer_option
* risk_score
* suspected_disease
* required_resource_code

---

## 모델

### severity_model.pkl

Decision Tree 기반 응급도 분류 모델

입력

* risk_score

출력

* KTAS 응급도 등급

---

## 실행 순서

1. collect_symptom_data.py
2. preprocess_symptom.py
3. build_triage_dataset.py
4. train_severity_model.py

---

## 최종 산출물

* naver_kin_symptom_cases.csv
* triage_rule_dataset.csv
* severity_model.pkl
