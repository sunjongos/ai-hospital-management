from dataclasses import dataclass
from typing import Dict, List, Any, Tuple
import math

@dataclass
class SystemsAIXAuditResult:
    passed: bool
    oring_performance_score: float
    bottleneck_link: str
    reallocation_passed: bool
    time_allocation: Dict[str, float]
    immune_triggers_tripped: List[str]
    actions: List[str]

def calculate_oring_organization_capital(
    A_aix: float,
    O1_approval_agility: float,
    O2_inter_center_cooperation: float,
    O3_field_internalization: float,
    O4_regulatory_embedding: float
) -> Tuple[float, str, bool]:
    """
    조직 자본 O-링 곱셈 방정식 (브린욜프슨 x 크레이머 모델)
    P_NDB = A_AIX * (O1 * O2 * O3 * O4)
    """
    O_vector = {
        "O1_결재민첩성": O1_approval_agility,
        "O2_센터협진성": O2_inter_center_cooperation,
        "O3_현장체화율": O3_field_internalization,
        "O4_규제내재화": O4_regulatory_embedding
    }
    
    product_O = O1_approval_agility * O2_inter_center_cooperation * O3_field_internalization * O4_regulatory_embedding
    P_ndb = round(A_aix * product_O, 4)
    
    min_key = min(O_vector, key=O_vector.get)
    min_val = O_vector[min_key]
    
    # 병목 임계값 0.40
    bottleneck_tripped = min_val < 0.40
    return P_ndb, min_key, bottleneck_tripped

def verify_ai_time_reallocation(
    r_ojt: float,
    r_care: float,
    r_recovery: float
) -> Tuple[bool, List[str]]:
    """
    AI 절감 시간 재배치 부등호:
    R_OJT >= 0.40, R_Care >= 0.40, R_Recovery <= 0.20
    """
    actions = []
    passed = True
    
    if r_ojt < 0.40:
        passed = False
        actions.append(f"[재배치 위반] 주니어 OJT 및 증례 코칭 비율({r_ojt*100:.1f}%) < 40% 기준 미달.")
    if r_care < 0.40:
        passed = False
        actions.append(f"[재배치 위반] 고밀도 환자 대면 케어 비율({r_care*100:.1f}%) < 40% 기준 미달.")
    if r_recovery > 0.20:
        passed = False
        actions.append(f"[재배치 위반] 회복 및 프로세스 정비 비율({r_recovery*100:.1f}%) > 20% 기준 초과.")
        
    return passed, actions

def audit_ndb_systems_aix(
    A_aix: float,
    O1: float, O2: float, O3: float, O4: float,
    r_ojt: float, r_care: float, r_recovery: float,
    uses_external_llm_without_wiki: bool,
    cuts_junior_hiring_or_skips_ojt: bool,
    has_phi_or_medical_ad_violation: bool
) -> SystemsAIXAuditResult:
    """
    INSA 3-Layer 전체 의사결정 면역 감사 엔진
    """
    triggers = []
    actions = []
    
    # 1. O-Ring 계산
    P_ndb, min_link, oring_bottleneck = calculate_oring_organization_capital(A_aix, O1, O2, O3, O4)
    if oring_bottleneck:
        triggers.append("[TRIGGER-ORING-ZERO]")
        actions.append(f"[면역 롤백] 조직 자본 병목 {min_link} < 0.40 감지! 고가 AI 툴 도입을 중단하고 조직 관행 개편을 선행하십시오.")

    # 2. 시간 재배치 감사
    realloc_passed, realloc_actions = verify_ai_time_reallocation(r_ojt, r_care, r_recovery)
    actions.extend(realloc_actions)
    
    if cuts_junior_hiring_or_skips_ojt or r_ojt < 0.40:
        triggers.append("[TRIGGER-OJT-COLLAPSE]")
        actions.append("[면역 롤백] AI 핑계 신입 채용 중단 또는 OJT 사다리 붕괴 감지! 인력 감축안을 기각하고 40/40/20 재배치안을 강제합니다.")

    # 3. 인지 외주 감사
    if uses_external_llm_without_wiki:
        triggers.append("[TRIGGER-COG-OFFLOAD]")
        actions.append("[면역 롤백] 원내 검증자료(NAS/Wiki) 없는 범용 LLM 단순위임 감지! 출고를 차단하고 세컨드 브레인 연결 및 반론 30%를 강제합니다.")

    # 4. 규제 닻 감사
    if has_phi_or_medical_ad_violation:
        triggers.append("[TRIGGER-REG-ANCHOR]")
        actions.append("[면역 롤백] 심평원 삭감 트리거, 의료법 제56조 위반 또는 PHI 외부 유출 위험 감지! 즉시 배포를 중단하고 비식별화 및 사전 감사를 거치십시오.")

    overall_passed = len(triggers) == 0 and realloc_passed
    if overall_passed:
        actions.append("NDB Systems AIX 4대 면역 게이트 및 O-링 조직 자본 검증 완전 통과.")

    return SystemsAIXAuditResult(
        passed=overall_passed,
        oring_performance_score=P_ndb,
        bottleneck_link=min_link,
        reallocation_passed=realloc_passed,
        time_allocation={"OJT": r_ojt, "Care": r_care, "Recovery": r_recovery},
        immune_triggers_tripped=triggers,
        actions=actions
    )

if __name__ == "__main__":
    res = audit_ndb_systems_aix(
        A_aix=1.5,
        O1=0.8, O2=0.35, O3=0.75, O4=0.9,
        r_ojt=0.30, r_care=0.50, r_recovery=0.20,
        uses_external_llm_without_wiki=True,
        cuts_junior_hiring_or_skips_ojt=True,
        has_phi_or_medical_ad_violation=False
    )
    print("Test Audit Passed:", res.passed)
    print("O-Ring Score:", res.oring_performance_score)
    print("Bottleneck:", res.bottleneck_link)
    print("Triggers Tripped:", res.immune_triggers_tripped)

def audit_ndb_md01_readiness(
    weekday_avg_beds: float,
    actual_bank_cash_eok: float,
    alos_days: float,
    notice_2027_1q_verified: bool
) -> Dict[str, Any]:
    """NDB-MD-01 선 내실 다지기 3대 하드 게이트 검증기"""
    actions = []
    gate1_beds = weekday_avg_beds >= 85.0
    gate2_cash = actual_bank_cash_eok >= 55.0
    gate3_notice = notice_2027_1q_verified

    if not gate1_beds:
        actions.append(f"[Gate 1 미달] 평일 재원병상({weekday_avg_beds:.1f}병상) < 85병상 기준. 조기 승격 금지, 입원 모수 선행 확보 필요.")
    if not gate2_cash:
        actions.append(f"[Gate 2 미달] 실보유 은행잔고({actual_bank_cash_eok:.1f}억) < 55.0억 필수안전선 침범. CAPEX 지출 전면 동결.")
    if not gate3_notice:
        actions.append("[Gate 3 미달] 2027.1Q 복지부 적합질환군 상세 코드 및 가-22 단가 고시 미확인. 세부 지표 대조 선행.")

    all_passed = gate1_beds and gate2_cash and gate3_notice
    decision = "종합병원 승격 및 2029 인증 역산 집행(YES)" if all_passed else "선(先) 내실 다지기 단계 유지(M=0 선승격 보류)"

    return {
        "ndb_md01_passed": all_passed,
        "gate1_beds_passed": gate1_beds,
        "gate2_cash_passed": gate2_cash,
        "gate3_notice_passed": gate3_notice,
        "alos_safe": alos_days <= 15.0,
        "decision": decision,
        "actions": actions
    }


def audit_mohw_2027_budget_track(
    track_name: str,
    is_demand_hospital_only: bool,
    cash_matching_krw: float,
    phi_secure_onprem: bool
) -> Dict[str, Any]:
    """2027 복지부 153.3조 실전 수혜 사전부검(Pre-Mortem) 가드레일 감사"""
    actions = []
    passed = True

    if not is_demand_hospital_only:
        passed = False
        actions.append("[행정 피로 경보] 병원 단독 주관기관 참여 금지. 공급기업 주관 컨소시엄의 실증 수요병원으로만 참여하십시오.")

    if cash_matching_krw > 50_000_000:
        passed = False
        actions.append(f"[현금 매칭 위험] 현금 매칭액({cash_matching_krw/10000:,.0f}만 원) > 5,000만 원 상한 초과. Bucket-1 안전현금 훼손으로 기각(M=0).")

    if not phi_secure_onprem:
        passed = False
        actions.append("[보안 경보] 환자 개인정보(PHI) 외부 유출 위험 감지. 100% 비식별화 및 온프레미스 연동을 명시하십시오.")

    if passed:
        actions.append(f"[{track_name}] 실전 수혜 및 국비 무자본 도입 적격 승인.")

    return {
        "track_name": track_name,
        "audit_passed": passed,
        "actions": actions
    }

