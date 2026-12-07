"""مولّد تلقائياً — مكتبة axiom_axle لـ APL.

مكتبة axle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية axle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AXIOM_AXLE_FUNCS = {
    "اكسل_أنواع_بروف_حالة": "axle.types.ProofState",
    "اكسل_أنواع_بروف_حالة_فروم_ريسبونس": "axle.types.ProofState.from_response",
    "اكسل_أنواع_تشيك_ريسبونس": "axle.types.CheckResponse",
    "اكسل_أنواع_تشيك_ريسبونس_فروم_ريسبونس": "axle.types.CheckResponse.from_response",
    "اكسل_أنواع_ثيوريم_2_سوري_ريسبونس": "axle.types.Theorem2SorryResponse",
    "اكسل_أنواع_ثيوريم_2_سوري_ريسبونس_فروم_ريسبونس": "axle.types.Theorem2SorryResponse.from_response",
    "اكسل_أنواع_ثيوريم_2_ليما_ريسبونس": "axle.types.Theorem2LemmaResponse",
    "اكسل_أنواع_ثيوريم_2_ليما_ريسبونس_فروم_ريسبونس": "axle.types.Theorem2LemmaResponse.from_response",
    "اكسل_أنواع_دوكومينت": "axle.types.Document",
    "اكسل_أنواع_دوكومينت_فروم_ريسبونس": "axle.types.Document.from_response",
    "اكسل_أنواع_ديسبروف_ريسبونس": "axle.types.DisproveResponse",
    "اكسل_أنواع_ديسبروف_ريسبونس_فروم_ريسبونس": "axle.types.DisproveResponse.from_response",
    "اكسل_أنواع_ريبير_بروفس_ريسبونس": "axle.types.RepairProofsResponse",
    "اكسل_أنواع_ريبير_بروفس_ريسبونس_فروم_ريسبونس": "axle.types.RepairProofsResponse.from_response",
    "اكسل_أنواع_رينام_ريسبونس": "axle.types.RenameResponse",
    "اكسل_أنواع_رينام_ريسبونس_فروم_ريسبونس": "axle.types.RenameResponse.from_response",
    "اكسل_أنواع_سوري_2_ليما_ريسبونس": "axle.types.Sorry2LemmaResponse",
    "اكسل_أنواع_سوري_2_ليما_ريسبونس_فروم_ريسبونس": "axle.types.Sorry2LemmaResponse.from_response",
    "اكسل_أنواع_سيمبليفي_ثيوريمس_ريسبونس": "axle.types.SimplifyTheoremsResponse",
    "اكسل_أنواع_سيمبليفي_ثيوريمس_ريسبونس_فروم_ريسبونس": "axle.types.SimplifyTheoremsResponse.from_response",
    "اكسل_أنواع_فيريفي_بروف_ريسبونس": "axle.types.VerifyProofResponse",
    "اكسل_أنواع_فيريفي_بروف_ريسبونس_فروم_ريسبونس": "axle.types.VerifyProofResponse.from_response",
    "اكسل_أنواع_فيريفي_بروف_نيجاتيون": "axle.types.VerifyProofNegation",
    "اكسل_أنواع_فيريفي_بروف_نيجاتيون_فروم_ريسبونس": "axle.types.VerifyProofNegation.from_response",
    "اكسل_أنواع_ميرج_ريسبونس": "axle.types.MergeResponse",
    "اكسل_أنواع_ميرج_ريسبونس_فروم_ريسبونس": "axle.types.MergeResponse.from_response",
    "اكسل_أنواع_ميساجيس": "axle.types.Messages",
    "اكسل_أنواع_ميساجيس_فروم_ريسبونس": "axle.types.Messages.from_response",
    "اكسل_أنواع_نورماليز_ريسبونس": "axle.types.NormalizeResponse",
    "اكسل_أنواع_نورماليز_ريسبونس_فروم_ريسبونس": "axle.types.NormalizeResponse.from_response",
    "اكسل_أنواع_هاف_2_سوري_ريسبونس": "axle.types.Have2SorryResponse",
    "اكسل_أنواع_هاف_2_سوري_ريسبونس_فروم_ريسبونس": "axle.types.Have2SorryResponse.from_response",
    "اكسل_أنواع_هاف_2_ليما_ريسبونس": "axle.types.Have2LemmaResponse",
    "اكسل_أنواع_هاف_2_ليما_ريسبونس_فروم_ريسبونس": "axle.types.Have2LemmaResponse.from_response",
    "اكسل_أنواع_يكستراكت_بروف_ستاتيس_ريسبونس": "axle.types.ExtractProofStatesResponse",
    "اكسل_أنواع_يكستراكت_بروف_ستاتيس_ريسبونس_فروم_ريسبونس": "axle.types.ExtractProofStatesResponse.from_response",
    "اكسل_أنواع_يكستراكت_ثيوريمس_ريسبونس": "axle.types.ExtractTheoremsResponse",
    "اكسل_أنواع_يكستراكت_ثيوريمس_ريسبونس_فروم_ريسبونس": "axle.types.ExtractTheoremsResponse.from_response",
    "اكسل_أنواع_يكستراكت_ديكلس_ريسبونس": "axle.types.ExtractDeclsResponse",
    "اكسل_أنواع_يكستراكت_ديكلس_ريسبونس_فروم_ريسبونس": "axle.types.ExtractDeclsResponse.from_response",
    "اكسل_كلينت_اكسل_كلينت": "axle.client.AxleClient",
    "اكسل_كلينت_اكسل_كلينت_أغلق": "axle.client.AxleClient.close",
    "اكسل_كلينت_اكسل_كلينت_بروف_ريمان": "axle.client.AxleClient.prove_riemann",
    "اكسل_كلينت_اكسل_كلينت_تشيك": "axle.client.AxleClient.check",
    "اكسل_كلينت_اكسل_كلينت_تشيك_ستاتوس": "axle.client.AxleClient.check_status",
    "اكسل_كلينت_اكسل_كلينت_ثيوريم_2_سوري": "axle.client.AxleClient.theorem2sorry",
    "اكسل_كلينت_اكسل_كلينت_ثيوريم_2_ليما": "axle.client.AxleClient.theorem2lemma",
    "اكسل_كلينت_اكسل_كلينت_جلب_لاتيست_ينفيرونمينت": "axle.client.AxleClient.get_latest_environment",
    "اكسل_كلينت_اكسل_كلينت_ديسبروف": "axle.client.AxleClient.disprove",
    "اكسل_كلينت_اكسل_كلينت_ريبير_بروفس": "axle.client.AxleClient.repair_proofs",
    "اكسل_كلينت_اكسل_كلينت_رينام": "axle.client.AxleClient.rename",
    "اكسل_كلينت_اكسل_كلينت_سوري_2_ليما": "axle.client.AxleClient.sorry2lemma",
    "اكسل_كلينت_اكسل_كلينت_سيمبليفي_ثيوريمس": "axle.client.AxleClient.simplify_theorems",
    "اكسل_كلينت_اكسل_كلينت_شغّل_واحد": "axle.client.AxleClient.run_one",
    "اكسل_كلينت_اكسل_كلينت_فيريفي_بروف": "axle.client.AxleClient.verify_proof",
    "اكسل_كلينت_اكسل_كلينت_ميرج": "axle.client.AxleClient.merge",
    "اكسل_كلينت_اكسل_كلينت_نورماليز": "axle.client.AxleClient.normalize",
    "اكسل_كلينت_اكسل_كلينت_هاف_2_سوري": "axle.client.AxleClient.have2sorry",
    "اكسل_كلينت_اكسل_كلينت_هاف_2_ليما": "axle.client.AxleClient.have2lemma",
    "اكسل_كلينت_اكسل_كلينت_يكستراكت_بروف_ستاتيس": "axle.client.AxleClient.extract_proof_states",
    "اكسل_كلينت_اكسل_كلينت_يكستراكت_ثيوريمس": "axle.client.AxleClient.extract_theorems",
    "اكسل_كلينت_اكسل_كلينت_يكستراكت_ديكلس": "axle.client.AxleClient.extract_decls",
    "اكسل_كلينت_اكسل_كلينت_ينفيرونمينتس": "axle.client.AxleClient.environments",
    "اكسل_هيلبيرس_احذف_كومينتس": "axle.helpers.remove_comments",
    "اكسل_هيلبيرس_ينلين_لين_ميساجيس": "axle.helpers.inline_lean_messages",
    "اكسل_يكسيبتيونس_اكسل_ابي_خطأ": "axle.exceptions.AxleApiError",
    "اكسل_يكسيبتيونس_اكسل_بروسير_لوجين_ريكويريد_خطأ": "axle.exceptions.AxleBrowserLoginRequiredError",
    "اكسل_يكسيبتيونس_اكسل_خطأ": "axle.exceptions.AxleError",
    "اكسل_يكسيبتيونس_اكسل_رونتيم_خطأ": "axle.exceptions.AxleRuntimeError",
    "اكسل_يكسيبتيونس_اكسل_فوربيدين_خطأ": "axle.exceptions.AxleForbiddenError",
    "اكسل_يكسيبتيونس_اكسل_كونفليكت_خطأ": "axle.exceptions.AxleConflictError",
    "اكسل_يكسيبتيونس_اكسل_معدل_ليميتيد_خطأ": "axle.exceptions.AxleRateLimitedError",
    "اكسل_يكسيبتيونس_اكسل_نوت_فاوند_خطأ": "axle.exceptions.AxleNotFoundError",
    "اكسل_يكسيبتيونس_اكسل_هل_ونافيلابل": "axle.exceptions.AxleIsUnavailable",
    "اكسل_يكسيبتيونس_اكسل_ينتيرنال_خطأ": "axle.exceptions.AxleInternalError",
    "اكسل_يكسيبتيونس_اكسل_ينفاليد_ارجومينت": "axle.exceptions.AxleInvalidArgument",
    "اكسل_يكسيبتيونس_لين_ريساورك_يكسيديد": "axle.exceptions.LeanResourceExceeded",
    "اكسل_يكسيبتيونس_لين_مهلة": "axle.exceptions.LeanTimeout",
    "اكسل_يندبوينتس_اوتبوت_فيلد": "axle.endpoints.OutputField",
    "اكسل_يندبوينتس_تول_ميساجيس_اوتبوت": "axle.endpoints.tool_messages_output",
    "اكسل_يندبوينتس_كلي_اوتبوت_إعداد": "axle.endpoints.CliOutputConfig",
    "اكسل_يندبوينتس_ينبوت_فيلد": "axle.endpoints.InputField",
    "اكسل_يندبوينتس_يندبوينت_ميتاداتا": "axle.endpoints.EndpointMetadata",
}

AXIOM_AXLE_CONSTS = {
    "اكسل_كلينت_اكسل_كلينت_BASE_مهلة_ثوانٍ": "axle.client.AxleClient.BASE_TIMEOUT_SECONDS",
    "اكسل_كلينت_اكسل_كلينت_MAX_كونكورينسي": "axle.client.AxleClient.MAX_CONCURRENCY",
    "اكسل_كلينت_اكسل_كلينت_افتراضي_URL": "axle.client.AxleClient.DEFAULT_URL",
    "اكسل_يندبوينتس_DECL_سيليكتيون_NOTE": "axle.endpoints.DECL_SELECTION_NOTE",
    "اكسل_يندبوينتس_دوكومينت_فيلدس_BASE": "axle.endpoints.DOCUMENT_FIELDS_BASE",
    "اكسل_يندبوينتس_ريبارس_NOTE": "axle.endpoints.REPARSE_NOTE",
}

IMPORT_MODULES = ['axle', 'axle.cli.main', 'axle.client', 'axle.endpoints', 'axle.exceptions', 'axle.helpers', 'axle.types']
IMPORT_CHECK = r"(?<![\w.])(?:axle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AXIOM_AXLE_HELP = [
    "# axiom_axle - مكتبة axle للغة APL",
]

_AXIOM_AXLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _axiom_axle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AXIOM_AXLE_CONSTS:
        return AXIOM_AXLE_CONSTS[word]
    if word in AXIOM_AXLE_FUNCS:
        return AXIOM_AXLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AXIOM_AXLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AXIOM_AXLE_TOKEN.sub(_axiom_axle_replace, text)
