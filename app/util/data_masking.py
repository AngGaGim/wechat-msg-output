import re
# from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import RecognizerResult, OperatorConfig
from presidio_analyzer.nlp_engine import SpacyNlpEngine
import zh_core_web_sm


class LoadedSpacyNlpEngine(SpacyNlpEngine):
    def __init__(self, loaded_spacy_model):
        super().__init__()
        self.nlp = {"zh": loaded_spacy_model}


# 指定实体识别模型
# provider = NlpEngineProvider(nlp_configuration={"nlp_engine_name": "spacy",
#                                                 "models": [{"lang_code": "zh", "model_name": "zh_core_web_trf"}]})

# nlp_engine = provider.create_engine()

nlp = zh_core_web_sm.load()
nlp_engine = LoadedSpacyNlpEngine(loaded_spacy_model=nlp)
analyzer = AnalyzerEngine(supported_languages=["zh"], nlp_engine=nlp_engine)
anonymizer = AnonymizerEngine()

# 指定实体识别类型
entities_to_analyze = ["PERSON", "LOCATION", "NRP", 'CREADIT_CARD']


class DataMasker:
    @staticmethod
    def run(text: str) -> str:
        patterns = {
            'phone': r'\b(\+?86[-\s]?)?1[3-9]\d{9}\b',  # 手机号
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',  # 邮箱
            'id_card': r'\b\d{15}|\d{18}|\d{17}X\b',  # 身份证号
        }

        def extract_match(match):
            match = match.group(0)
            return match[:5] + ((len(match)) - 5) * '*'

        # 手机号、邮箱、身份证号脱敏
        for key, pattern in patterns.items():
            text = re.sub(pattern, extract_match, text)

        recognizer_result = DataMasker.analyze(text)
        text = DataMasker.anonymize(text, recognizer_result)

        return text

    @staticmethod
    def process_person(person):
        length = len(person)
        if length == 1:
            return person + '**'
        else:
            return person[0] + (length - 1) * '*'

    @staticmethod
    def process_address(address):
        pattern = r'(\w+省|\w+市|\w+区|\w+镇|\w+小区|\w+路)'

        def replace_address(match):
            match = match.group()
            length = len(match)
            if '省' in match:
                return (length - 1) * '*' + '省'
            elif '市' in match:
                return (length - 1) * '*' + '市'
            elif '区' in match:
                return (length - 1) * '*' + '区'
            elif '镇' in match:
                return (length - 1) * '*' + '镇'
            elif '小区' in match:
                return (length - 1) * '*' + '小区'
            elif '路' in match:
                return (length - 1) * '*' + '路'
            return match

        if bool(re.search(pattern, address)):
            result = re.sub(pattern, replace_address, address)
        else:
            result = address[0] + (len(address) - 1) * '*'
        return result

    @staticmethod
    def analyze(text: str) -> RecognizerResult:
        recognizer_result = analyzer.analyze(text=text, entities=entities_to_analyze, language='zh')
        return recognizer_result

    @staticmethod
    def anonymize(text: str, recognizer_result: RecognizerResult) -> str:
        operators = {
            "PERSON": OperatorConfig("custom", {'lambda': DataMasker.process_person}),
            "LOCATION": OperatorConfig("custom", {'lambda': DataMasker.process_address}),
        }

        anonymized_text = anonymizer.anonymize(text=text, analyzer_results=recognizer_result,
                                               operators=operators)
        return anonymized_text.text

# #
# if __name__ == '__main__':
#     text = '刘，我在内蒙古'
#     text = '张三 ，350582277707175720 我在***路这里'
#     text= '那后面的地址也要加后溪镇?'
#     text = DataMasker.run(text)
#     print(text)
