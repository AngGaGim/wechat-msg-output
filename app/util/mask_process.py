# from presidio_analyzer.nlp_engine import NlpEngineProvider
# from presidio_analyzer import AnalyzerEngine
# from presidio_anonymizer import AnonymizerEngine
# from presidio_anonymizer.entities import RecognizerResult, OperatorConfig
# import re, time
#
# start_time=time.time()
# provider = NlpEngineProvider(nlp_configuration={"nlp_engine_name": "spacy",
#                                                 "models": [{"lang_code": "zh", "model_name": "zh_core_web_trf"}]})
# # 获取 NLP 引擎实例
# nlp_engine = provider.create_engine()
# # 创建分析引擎，使用获取的 NLP 引擎
# analyzer = AnalyzerEngine(supported_languages=["zh"], nlp_engine=nlp_engine)
# # 指定要识别的实体类型: 电话号码、人名、地址、身份证号、银行卡号
# entities_to_analyze = ["PHONE_NUMBER", "PERSON", "LOCATION", "NRP", "CREADIT_CARD", "ID_CARD"]
# end_time=time.time()
# print("加载模型",end_time-start_time)
#
# def masking_id_card(text):
#     id_card_pattern = r'\d{17}[\dXx]|\b\d{15}'
#
#     def extract_id_card(match):
#         id_card = match.group(0)
#         return id_card[:5] + (len(id_card) - 5) * '*'
#
#     anonymized_text = re.sub(id_card_pattern, extract_id_card, text)
#
#     return anonymized_text
#
#
# def masking_address(address_cn):
#     pattern = re.compile('(.*?)路|(.*?)市')
#     new_add = re.sub(pattern, '*', address_cn)
#     return
#
#
# def masking(text_cn):
#     start_time = time.time()
#     results_cn = analyzer.analyze(text=text_cn, entities=entities_to_analyze, language='zh')
#     # 创建匿名化引擎
#     anonymizer = AnonymizerEngine()
#     # 匿名化中文文本
#     anonymized_text_cn = anonymizer.anonymize(text=text_cn, analyzer_results=results_cn, operators={
#         "LOCATION": OperatorConfig("mask", {'chars_to_mask': 5, 'masking_char': "*", 'from_end': False}),
#         "PHONE_NUMBER": OperatorConfig("mask", {'chars_to_mask': 10, 'masking_char': "*", 'from_end': True}),
#         "PERSON": OperatorConfig("mask", {'chars_to_mask': 1, 'masking_char': "*", 'from_end': True}),
#     })
#     text = masking_id_card(anonymized_text_cn.text)
#     print(text)
#     end_time = time.time()
#     print(end_time - start_time)
#
#
# masking('我叫刘哈，我的电话是15159549461，身份证号350582200109135020，我朋友叫小黄，我在北京东路')
