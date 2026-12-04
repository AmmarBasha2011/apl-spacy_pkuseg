"""مولّد تلقائياً — مكتبة spacy_pkuseg لـ APL.

مكتبة spacy_pkuseg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spacy_pkuseg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPACY_PKUSEG_FUNCS = {
    "سباسي_بكوسيج_بريبروسيسير": "spacy_pkuseg.Preprocesser",
    "سباسي_بكوسيج_بريبروسيسير_أدرج": "spacy_pkuseg.Preprocesser.insert",
    "سباسي_بكوسيج_بريبروسيسير_سولف": "spacy_pkuseg.Preprocesser.solve",
    "سباسي_بكوسيج_بكوسيج": "spacy_pkuseg.pkuseg",
    "سباسي_بكوسيج_بكوسيج_كوت": "spacy_pkuseg.pkuseg.cut",
    "سباسي_بكوسيج_بوستاج_بوستاج": "spacy_pkuseg.postag.Postag",
    "سباسي_بكوسيج_بوستاج_بوستاج_تاج": "spacy_pkuseg.postag.Postag.tag",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_جلب_نود_فيتوريس": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.get_node_features",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_جلب_نود_فيتوريس_يدكس": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.get_node_features_idx",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_حمّل": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.load",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_ساف": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.save",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_كونفيرت_فيتور_ملف_إلى_يدكس_ملف": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.convert_feature_file_to_idx_file",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_كونفيرت_نص_ملف_إلى_فيتور_ملف": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.convert_text_file_to_feature_file",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_كيورد_رينام": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.keyword_rename",
    "سباسي_بكوسيج_بوستاج_فيتور_يكستراكتور_فيتور_يكستراكتور_نورماليز_نص": "spacy_pkuseg.postag.feature_extractor.FeatureExtractor.normalize_text",
    "سباسي_بكوسيج_بوستاج_موديل_موديل": "spacy_pkuseg.postag.model.Model",
    "سباسي_بكوسيج_بوستاج_موديل_موديل_جديد": "spacy_pkuseg.postag.model.Model.new",
    "سباسي_بكوسيج_بوستاج_موديل_موديل_حمّل": "spacy_pkuseg.postag.model.Model.load",
    "سباسي_بكوسيج_بوستاج_موديل_موديل_ساف": "spacy_pkuseg.postag.model.Model.save",
    "سباسي_بكوسيج_بوستبروسيسير": "spacy_pkuseg.Postprocesser",
    "سباسي_بكوسيج_بوستبروسيسير_بوست_بروسيس": "spacy_pkuseg.Postprocesser.post_process",
    "سباسي_بكوسيج_بيانات_بيانات_ضبط": "spacy_pkuseg.data.DataSet",
    "سباسي_بكوسيج_بيانات_بيانات_ضبط_ألحق": "spacy_pkuseg.data.DataSet.append",
    "سباسي_بكوسيج_بيانات_بيانات_ضبط_امسح": "spacy_pkuseg.data.DataSet.clear",
    "سباسي_بكوسيج_بيانات_بيانات_ضبط_حمّل": "spacy_pkuseg.data.DataSet.load",
    "سباسي_بكوسيج_بيانات_بيانات_ضبط_ريسيز": "spacy_pkuseg.data.DataSet.resize",
    "سباسي_بكوسيج_بيانات_بيانات_ضبط_عشوائي_شوفل": "spacy_pkuseg.data.DataSet.randomShuffle",
    "سباسي_بكوسيج_بيانات_بيانات_ضبط_مكرر": "spacy_pkuseg.data.DataSet.iterator",
    "سباسي_بكوسيج_بيانات_يكسامبل": "spacy_pkuseg.data.Example",
    "سباسي_بكوسيج_تري_نود": "spacy_pkuseg.TrieNode",
    "سباسي_بكوسيج_ترين": "spacy_pkuseg.train",
    "سباسي_بكوسيج_ترينير_ترين": "spacy_pkuseg.trainer.train",
    "سباسي_بكوسيج_ترينير_ترينير": "spacy_pkuseg.trainer.Trainer",
    "سباسي_بكوسيج_ترينير_ترينير_ترين_يبوتش": "spacy_pkuseg.trainer.Trainer.train_epoch",
    "سباسي_بكوسيج_ترينير_ترينير_تيست": "spacy_pkuseg.trainer.Trainer.test",
    "سباسي_بكوسيج_تيست": "spacy_pkuseg.test",
    "سباسي_بكوسيج_جرادينت_جلب_جراد_CRF": "spacy_pkuseg.gradient.get_grad_CRF",
    "سباسي_بكوسيج_جرادينت_جلب_جراد_SGD_مينيباتش": "spacy_pkuseg.gradient.get_grad_SGD_minibatch",
    "سباسي_بكوسيج_دونلود_دونلود_موديل": "spacy_pkuseg.download.download_model",
    "سباسي_بكوسيج_دونلود_فك_الضم_ملف": "spacy_pkuseg.download.unzip_file",
    "سباسي_بكوسيج_ريس_سوماريز_اكتب": "spacy_pkuseg.res_summarize.write",
    "سباسي_بكوسيج_ريس_سوماريز_توماتريكس": "spacy_pkuseg.res_summarize.tomatrix",
    "سباسي_بكوسيج_ريس_سوماريز_سوماريز": "spacy_pkuseg.res_summarize.summarize",
    "سباسي_بكوسيج_سكورير_جلب_تشونكس": "spacy_pkuseg.scorer.getChunks",
    "سباسي_بكوسيج_سكورير_جلب_جديد_تاج_قائمة": "spacy_pkuseg.scorer.getNewTagList",
    "سباسي_بكوسيج_سكورير_جلب_فسكور": "spacy_pkuseg.scorer.getFscore",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور": "spacy_pkuseg.feature_extractor.FeatureExtractor",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_بويلد": "spacy_pkuseg.feature_extractor.FeatureExtractor.build",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_جلب_نود_فيتوريس": "spacy_pkuseg.feature_extractor.FeatureExtractor.get_node_features",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_جلب_نود_فيتوريس_يدكس": "spacy_pkuseg.feature_extractor.FeatureExtractor.get_node_features_idx",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_حمّل": "spacy_pkuseg.feature_extractor.FeatureExtractor.load",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_ساف": "spacy_pkuseg.feature_extractor.FeatureExtractor.save",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_كونفيرت_فيتور_ملف_إلى_يدكس_ملف": "spacy_pkuseg.feature_extractor.FeatureExtractor.convert_feature_file_to_idx_file",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_كونفيرت_نص_ملف_إلى_فيتور_ملف": "spacy_pkuseg.feature_extractor.FeatureExtractor.convert_text_file_to_feature_file",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_كيورد_رينام": "spacy_pkuseg.feature_extractor.FeatureExtractor.keyword_rename",
    "سباسي_بكوسيج_فيتور_يكستراكتور_فيتور_يكستراكتور_نورماليز_نص": "spacy_pkuseg.feature_extractor.FeatureExtractor.normalize_text",
    "سباسي_بكوسيج_موديل_موديل": "spacy_pkuseg.model.Model",
    "سباسي_بكوسيج_موديل_موديل_جديد": "spacy_pkuseg.model.Model.new",
    "سباسي_بكوسيج_موديل_موديل_حمّل": "spacy_pkuseg.model.Model.load",
    "سباسي_بكوسيج_موديل_موديل_ساف": "spacy_pkuseg.model.Model.save",
    "سباسي_بكوسيج_موديل_موديل_يكسباند": "spacy_pkuseg.model.Model.expand",
    "سباسي_بكوسيج_وبتيميزير_ADF": "spacy_pkuseg.optimizer.ADF",
    "سباسي_بكوسيج_وبتيميزير_ADF_وبتيميز": "spacy_pkuseg.optimizer.ADF.optimize",
    "سباسي_بكوسيج_وبتيميزير_وبتيميزير": "spacy_pkuseg.optimizer.Optimizer",
    "سباسي_بكوسيج_وبتيميزير_وبتيميزير_كونفيرج_تيست": "spacy_pkuseg.optimizer.Optimizer.converge_test",
    "سباسي_بكوسيج_وبتيميزير_وبتيميزير_وبتيميز": "spacy_pkuseg.optimizer.Optimizer.optimize",
    "سباسي_بكوسيج_ينفيرينك_بيليف": "spacy_pkuseg.inference.belief",
}

SPACY_PKUSEG_CONSTS = {
}

IMPORT_MODULES = ['spacy_pkuseg', 'spacy_pkuseg.config', 'spacy_pkuseg.data', 'spacy_pkuseg.download', 'spacy_pkuseg.feature_extractor', 'spacy_pkuseg.gradient', 'spacy_pkuseg.inference', 'spacy_pkuseg.model', 'spacy_pkuseg.optimizer', 'spacy_pkuseg.postag', 'spacy_pkuseg.postag.feature_extractor', 'spacy_pkuseg.postag.model', 'spacy_pkuseg.res_summarize', 'spacy_pkuseg.scorer', 'spacy_pkuseg.trainer']
IMPORT_CHECK = r"(?<![\w.])(?:spacy_pkuseg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPACY_PKUSEG_HELP = [
    "# spacy_pkuseg - مكتبة spacy_pkuseg للغة APL",
]

_SPACY_PKUSEG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spacy_pkuseg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPACY_PKUSEG_CONSTS:
        return SPACY_PKUSEG_CONSTS[word]
    if word in SPACY_PKUSEG_FUNCS:
        return SPACY_PKUSEG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPACY_PKUSEG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPACY_PKUSEG_TOKEN.sub(_spacy_pkuseg_replace, text)
