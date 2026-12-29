Last updated: 2026-12-07

# مكتبة axiom_axle للغة APL

مكتبة axle للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `axle`.

## التثبيت

```
عمار مكتبة تحميل axiom_axle
```

أو من داخل مشروعك:

```apl
استورد axle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `axle`، فلازم تكون متسطبة:

```
pip install axiom-axle
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 83، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكسل_أنواع_بروف_حالة` | `axle.types.ProofState` | دالة |
| `اكسل_أنواع_بروف_حالة_فروم_ريسبونس` | `axle.types.ProofState.from_response` | دالة |
| `اكسل_أنواع_تشيك_ريسبونس` | `axle.types.CheckResponse` | دالة |
| `اكسل_أنواع_تشيك_ريسبونس_فروم_ريسبونس` | `axle.types.CheckResponse.from_response` | دالة |
| `اكسل_أنواع_ثيوريم_2_سوري_ريسبونس` | `axle.types.Theorem2SorryResponse` | دالة |
| `اكسل_أنواع_ثيوريم_2_سوري_ريسبونس_فروم_ريسبونس` | `axle.types.Theorem2SorryResponse.from_response` | دالة |
| `اكسل_أنواع_ثيوريم_2_ليما_ريسبونس` | `axle.types.Theorem2LemmaResponse` | دالة |
| `اكسل_أنواع_ثيوريم_2_ليما_ريسبونس_فروم_ريسبونس` | `axle.types.Theorem2LemmaResponse.from_response` | دالة |
| `اكسل_أنواع_دوكومينت` | `axle.types.Document` | دالة |
| `اكسل_أنواع_دوكومينت_فروم_ريسبونس` | `axle.types.Document.from_response` | دالة |
| `اكسل_أنواع_ديسبروف_ريسبونس` | `axle.types.DisproveResponse` | دالة |
| `اكسل_أنواع_ديسبروف_ريسبونس_فروم_ريسبونس` | `axle.types.DisproveResponse.from_response` | دالة |
| `اكسل_أنواع_ريبير_بروفس_ريسبونس` | `axle.types.RepairProofsResponse` | دالة |
| `اكسل_أنواع_ريبير_بروفس_ريسبونس_فروم_ريسبونس` | `axle.types.RepairProofsResponse.from_response` | دالة |
| `اكسل_أنواع_رينام_ريسبونس` | `axle.types.RenameResponse` | دالة |
| `اكسل_أنواع_رينام_ريسبونس_فروم_ريسبونس` | `axle.types.RenameResponse.from_response` | دالة |
| `اكسل_أنواع_سوري_2_ليما_ريسبونس` | `axle.types.Sorry2LemmaResponse` | دالة |
| `اكسل_أنواع_سوري_2_ليما_ريسبونس_فروم_ريسبونس` | `axle.types.Sorry2LemmaResponse.from_response` | دالة |
| `اكسل_أنواع_سيمبليفي_ثيوريمس_ريسبونس` | `axle.types.SimplifyTheoremsResponse` | دالة |
| `اكسل_أنواع_سيمبليفي_ثيوريمس_ريسبونس_فروم_ريسبونس` | `axle.types.SimplifyTheoremsResponse.from_response` | دالة |
| `اكسل_أنواع_فيريفي_بروف_ريسبونس` | `axle.types.VerifyProofResponse` | دالة |
| `اكسل_أنواع_فيريفي_بروف_ريسبونس_فروم_ريسبونس` | `axle.types.VerifyProofResponse.from_response` | دالة |
| `اكسل_أنواع_فيريفي_بروف_نيجاتيون` | `axle.types.VerifyProofNegation` | دالة |
| `اكسل_أنواع_فيريفي_بروف_نيجاتيون_فروم_ريسبونس` | `axle.types.VerifyProofNegation.from_response` | دالة |
| `اكسل_أنواع_ميرج_ريسبونس` | `axle.types.MergeResponse` | دالة |
| `اكسل_أنواع_ميرج_ريسبونس_فروم_ريسبونس` | `axle.types.MergeResponse.from_response` | دالة |
| `اكسل_أنواع_ميساجيس` | `axle.types.Messages` | دالة |
| `اكسل_أنواع_ميساجيس_فروم_ريسبونس` | `axle.types.Messages.from_response` | دالة |
| `اكسل_أنواع_نورماليز_ريسبونس` | `axle.types.NormalizeResponse` | دالة |
| `اكسل_أنواع_نورماليز_ريسبونس_فروم_ريسبونس` | `axle.types.NormalizeResponse.from_response` | دالة |
| `اكسل_أنواع_هاف_2_سوري_ريسبونس` | `axle.types.Have2SorryResponse` | دالة |
| `اكسل_أنواع_هاف_2_سوري_ريسبونس_فروم_ريسبونس` | `axle.types.Have2SorryResponse.from_response` | دالة |
| `اكسل_أنواع_هاف_2_ليما_ريسبونس` | `axle.types.Have2LemmaResponse` | دالة |
| `اكسل_أنواع_هاف_2_ليما_ريسبونس_فروم_ريسبونس` | `axle.types.Have2LemmaResponse.from_response` | دالة |
| `اكسل_أنواع_يكستراكت_بروف_ستاتيس_ريسبونس` | `axle.types.ExtractProofStatesResponse` | دالة |
| `اكسل_أنواع_يكستراكت_بروف_ستاتيس_ريسبونس_فروم_ريسبونس` | `axle.types.ExtractProofStatesResponse.from_response` | دالة |
| `اكسل_أنواع_يكستراكت_ثيوريمس_ريسبونس` | `axle.types.ExtractTheoremsResponse` | دالة |
| `اكسل_أنواع_يكستراكت_ثيوريمس_ريسبونس_فروم_ريسبونس` | `axle.types.ExtractTheoremsResponse.from_response` | دالة |
| `اكسل_أنواع_يكستراكت_ديكلس_ريسبونس` | `axle.types.ExtractDeclsResponse` | دالة |
| `اكسل_أنواع_يكستراكت_ديكلس_ريسبونس_فروم_ريسبونس` | `axle.types.ExtractDeclsResponse.from_response` | دالة |
| `اكسل_كلينت_اكسل_كلينت` | `axle.client.AxleClient` | دالة |
| `اكسل_كلينت_اكسل_كلينت_أغلق` | `axle.client.AxleClient.close` | دالة |
| `اكسل_كلينت_اكسل_كلينت_بروف_ريمان` | `axle.client.AxleClient.prove_riemann` | دالة |
| `اكسل_كلينت_اكسل_كلينت_تشيك` | `axle.client.AxleClient.check` | دالة |
| `اكسل_كلينت_اكسل_كلينت_تشيك_ستاتوس` | `axle.client.AxleClient.check_status` | دالة |
| `اكسل_كلينت_اكسل_كلينت_ثيوريم_2_سوري` | `axle.client.AxleClient.theorem2sorry` | دالة |
| `اكسل_كلينت_اكسل_كلينت_ثيوريم_2_ليما` | `axle.client.AxleClient.theorem2lemma` | دالة |
| `اكسل_كلينت_اكسل_كلينت_جلب_لاتيست_ينفيرونمينت` | `axle.client.AxleClient.get_latest_environment` | دالة |
| `اكسل_كلينت_اكسل_كلينت_ديسبروف` | `axle.client.AxleClient.disprove` | دالة |
| `اكسل_كلينت_اكسل_كلينت_ريبير_بروفس` | `axle.client.AxleClient.repair_proofs` | دالة |
| `اكسل_كلينت_اكسل_كلينت_رينام` | `axle.client.AxleClient.rename` | دالة |
| `اكسل_كلينت_اكسل_كلينت_سوري_2_ليما` | `axle.client.AxleClient.sorry2lemma` | دالة |
| `اكسل_كلينت_اكسل_كلينت_سيمبليفي_ثيوريمس` | `axle.client.AxleClient.simplify_theorems` | دالة |
| `اكسل_كلينت_اكسل_كلينت_شغّل_واحد` | `axle.client.AxleClient.run_one` | دالة |
| `اكسل_كلينت_اكسل_كلينت_فيريفي_بروف` | `axle.client.AxleClient.verify_proof` | دالة |
| `اكسل_كلينت_اكسل_كلينت_ميرج` | `axle.client.AxleClient.merge` | دالة |
| `اكسل_كلينت_اكسل_كلينت_نورماليز` | `axle.client.AxleClient.normalize` | دالة |
| `اكسل_كلينت_اكسل_كلينت_هاف_2_سوري` | `axle.client.AxleClient.have2sorry` | دالة |
| `اكسل_كلينت_اكسل_كلينت_هاف_2_ليما` | `axle.client.AxleClient.have2lemma` | دالة |
| `اكسل_كلينت_اكسل_كلينت_يكستراكت_بروف_ستاتيس` | `axle.client.AxleClient.extract_proof_states` | دالة |
| `اكسل_كلينت_اكسل_كلينت_يكستراكت_ثيوريمس` | `axle.client.AxleClient.extract_theorems` | دالة |
| `اكسل_كلينت_اكسل_كلينت_يكستراكت_ديكلس` | `axle.client.AxleClient.extract_decls` | دالة |
| `اكسل_كلينت_اكسل_كلينت_ينفيرونمينتس` | `axle.client.AxleClient.environments` | دالة |
| `اكسل_هيلبيرس_احذف_كومينتس` | `axle.helpers.remove_comments` | دالة |
| `اكسل_هيلبيرس_ينلين_لين_ميساجيس` | `axle.helpers.inline_lean_messages` | دالة |
| `اكسل_يكسيبتيونس_اكسل_ابي_خطأ` | `axle.exceptions.AxleApiError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_بروسير_لوجين_ريكويريد_خطأ` | `axle.exceptions.AxleBrowserLoginRequiredError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_خطأ` | `axle.exceptions.AxleError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_رونتيم_خطأ` | `axle.exceptions.AxleRuntimeError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_فوربيدين_خطأ` | `axle.exceptions.AxleForbiddenError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_كونفليكت_خطأ` | `axle.exceptions.AxleConflictError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_معدل_ليميتيد_خطأ` | `axle.exceptions.AxleRateLimitedError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_نوت_فاوند_خطأ` | `axle.exceptions.AxleNotFoundError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_هل_ونافيلابل` | `axle.exceptions.AxleIsUnavailable` | دالة |
| `اكسل_يكسيبتيونس_اكسل_ينتيرنال_خطأ` | `axle.exceptions.AxleInternalError` | دالة |
| `اكسل_يكسيبتيونس_اكسل_ينفاليد_ارجومينت` | `axle.exceptions.AxleInvalidArgument` | دالة |
| `اكسل_يكسيبتيونس_لين_ريساورك_يكسيديد` | `axle.exceptions.LeanResourceExceeded` | دالة |
| `اكسل_يكسيبتيونس_لين_مهلة` | `axle.exceptions.LeanTimeout` | دالة |
| `اكسل_يندبوينتس_اوتبوت_فيلد` | `axle.endpoints.OutputField` | دالة |
| `اكسل_يندبوينتس_تول_ميساجيس_اوتبوت` | `axle.endpoints.tool_messages_output` | دالة |
| `اكسل_يندبوينتس_كلي_اوتبوت_إعداد` | `axle.endpoints.CliOutputConfig` | دالة |
| `اكسل_يندبوينتس_ينبوت_فيلد` | `axle.endpoints.InputField` | دالة |
| `اكسل_يندبوينتس_يندبوينت_ميتاداتا` | `axle.endpoints.EndpointMetadata` | دالة |
| `اكسل_كلينت_اكسل_كلينت_BASE_مهلة_ثوانٍ` | `axle.client.AxleClient.BASE_TIMEOUT_SECONDS` | ثابت |
| `اكسل_كلينت_اكسل_كلينت_MAX_كونكورينسي` | `axle.client.AxleClient.MAX_CONCURRENCY` | ثابت |
| `اكسل_كلينت_اكسل_كلينت_افتراضي_URL` | `axle.client.AxleClient.DEFAULT_URL` | ثابت |
| `اكسل_يندبوينتس_DECL_سيليكتيون_NOTE` | `axle.endpoints.DECL_SELECTION_NOTE` | ثابت |
| `اكسل_يندبوينتس_دوكومينت_فيلدس_BASE` | `axle.endpoints.DOCUMENT_FIELDS_BASE` | ثابت |
| `اكسل_يندبوينتس_ريبارس_NOTE` | `axle.endpoints.REPARSE_NOTE` | ثابت |
