"""مولّد تلقائياً — مكتبة selfies لـ APL.

تمثيل الجزيئات لتعلم الآلة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية selfies، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SELFIES_FUNCS = {
    "سيلفي_بوند_كونسترينتس_جلب_بريسيت_كونسترينتس": "selfies.bond_constraints.get_preset_constraints",
    "سيلفي_بوند_كونسترينتس_جلب_سيمانتيك_كونسترينتس": "selfies.bond_constraints.get_semantic_constraints",
    "سيلفي_بوند_كونسترينتس_ضبط_سيمانتيك_كونسترينتس": "selfies.bond_constraints.set_semantic_constraints",
    "سيلفي_جرامار_روليس_التالي_اتوم_حالة": "selfies.grammar_rules.next_atom_state",
    "سيلفي_جرامار_روليس_التالي_برانتش_حالة": "selfies.grammar_rules.next_branch_state",
    "سيلفي_جرامار_روليس_التالي_رينج_حالة": "selfies.grammar_rules.next_ring_state",
    "سيلفي_جرامار_روليس_بروسيس_اتوم_سيمبول": "selfies.grammar_rules.process_atom_symbol",
    "سيلفي_جرامار_روليس_بروسيس_برانتش_سيمبول": "selfies.grammar_rules.process_branch_symbol",
    "سيلفي_جرامار_روليس_بروسيس_رينج_سيمبول": "selfies.grammar_rules.process_ring_symbol",
    "سيلفي_جرامار_روليس_جلب_سيلفيس_فروم_فهرس": "selfies.grammar_rules.get_selfies_from_index",
    "سيلفي_جرامار_روليس_جلب_فهرس_فروم_سيلفيس": "selfies.grammar_rules.get_index_from_selfies",
    "سيلفي_كومباتيبيليتي_موديرنيز_سيمبول": "selfies.compatibility.modernize_symbol",
    "سيلفي_مول_جراف_اتريبوتيون": "selfies.mol_graph.Attribution",
    "سيلفي_مول_جراف_اتريبوتيون_طبّق": "selfies.mol_graph.AttributionMap",
    "سيلفي_مول_جراف_اتوم": "selfies.mol_graph.Atom",
    "سيلفي_مول_جراف_اتوم_ينفيرت_تشيراليتي": "selfies.mol_graph.Atom.invert_chirality",
    "سيلفي_مول_جراف_ديريكتيد_بوند": "selfies.mol_graph.DirectedBond",
    "سيلفي_مول_جراف_موليكولار_جراف": "selfies.mol_graph.MolecularGraph",
    "سيلفي_مول_جراف_موليكولار_جراف_أضف_اتريبوتيون": "selfies.mol_graph.MolecularGraph.add_attribution",
    "سيلفي_مول_جراف_موليكولار_جراف_أضف_اتوم": "selfies.mol_graph.MolecularGraph.add_atom",
    "سيلفي_مول_جراف_موليكولار_جراف_أضف_بلاسيهولدير_بوند": "selfies.mol_graph.MolecularGraph.add_placeholder_bond",
    "سيلفي_مول_جراف_موليكولار_جراف_أضف_بوند": "selfies.mol_graph.MolecularGraph.add_bond",
    "سيلفي_مول_جراف_موليكولار_جراف_أضف_رينج_بوند": "selfies.mol_graph.MolecularGraph.add_ring_bond",
    "سيلفي_مول_جراف_موليكولار_جراف_جلب_اتريبوتيون": "selfies.mol_graph.MolecularGraph.get_attribution",
    "سيلفي_مول_جراف_موليكولار_جراف_جلب_اتوم": "selfies.mol_graph.MolecularGraph.get_atom",
    "سيلفي_مول_جراف_موليكولار_جراف_جلب_اتومس": "selfies.mol_graph.MolecularGraph.get_atoms",
    "سيلفي_مول_جراف_موليكولار_جراف_جلب_اوت_ديربوندس": "selfies.mol_graph.MolecularGraph.get_out_dirbonds",
    "سيلفي_مول_جراف_موليكولار_جراف_جلب_بوند_عدد": "selfies.mol_graph.MolecularGraph.get_bond_count",
    "سيلفي_مول_جراف_موليكولار_جراف_جلب_ديربوند": "selfies.mol_graph.MolecularGraph.get_dirbond",
    "سيلفي_مول_جراف_موليكولار_جراف_جلب_روتس": "selfies.mol_graph.MolecularGraph.get_roots",
    "سيلفي_مول_جراف_موليكولار_جراف_حدّث_بوند_وردير": "selfies.mol_graph.MolecularGraph.update_bond_order",
    "سيلفي_مول_جراف_موليكولار_جراف_كيكوليز": "selfies.mol_graph.MolecularGraph.kekulize",
    "سيلفي_مول_جراف_موليكولار_جراف_يس_كيكوليزيد": "selfies.mol_graph.MolecularGraph.is_kekulized",
    "سيلفي_مول_جراف_موليكولار_جراف_يملك_اوت_رينج_بوند": "selfies.mol_graph.MolecularGraph.has_out_ring_bond",
    "سيلفي_مول_جراف_موليكولار_جراف_يملك_بوند": "selfies.mol_graph.MolecularGraph.has_bond",
    "سيلفي_وتيلس_سميليس_وتيلس_اتوم_إلى_سميليس": "selfies.utils.smiles_utils.atom_to_smiles",
    "سيلفي_وتيلس_سميليس_وتيلس_بوند_إلى_سميليس": "selfies.utils.smiles_utils.bond_to_smiles",
    "سيلفي_وتيلس_سميليس_وتيلس_توكينيز_سميليس": "selfies.utils.smiles_utils.tokenize_smiles",
    "سيلفي_وتيلس_سميليس_وتيلس_سميليس_إلى_اتوم": "selfies.utils.smiles_utils.smiles_to_atom",
    "سيلفي_وتيلس_سميليس_وتيلس_سميليس_إلى_بوند": "selfies.utils.smiles_utils.smiles_to_bond",
    "سيلفي_وتيلس_سميليس_وتيلس_سميليس_إلى_مول": "selfies.utils.smiles_utils.smiles_to_mol",
    "سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين": "selfies.utils.smiles_utils.SMILESToken",
    "سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين_أنواع": "selfies.utils.smiles_utils.SMILESTokenTypes",
    "سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين_يكستراكت_بوند_حرف": "selfies.utils.smiles_utils.SMILESToken.extract_bond_char",
    "سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين_يكستراكت_سيمبول": "selfies.utils.smiles_utils.SMILESToken.extract_symbol",
    "سيلفي_وتيلس_سميليس_وتيلس_مول_إلى_سميليس": "selfies.utils.smiles_utils.mol_to_smiles",
    "سيلفي_وتيلس_سيلفيس_وتيلس_جلب_الفابيت_فروم_سيلفيس": "selfies.utils.selfies_utils.get_alphabet_from_selfies",
    "سيلفي_وتيلس_سيلفيس_وتيلس_طول_سيلفيس": "selfies.utils.selfies_utils.len_selfies",
    "سيلفي_وتيلس_سيلفيس_وتيلس_قسّم_سيلفيس": "selfies.utils.selfies_utils.split_selfies",
    "سيلفي_وتيلس_ماتشينج_وتيلس_جد_بيرفيكت_ماتشينج": "selfies.utils.matching_utils.find_perfect_matching",
    "سيلفي_وتيلس_ينكودينج_وتيلس_باتش_سيلفيس_إلى_فلات_هوت": "selfies.utils.encoding_utils.batch_selfies_to_flat_hot",
    "سيلفي_وتيلس_ينكودينج_وتيلس_باتش_فلات_هوت_إلى_سيلفيس": "selfies.utils.encoding_utils.batch_flat_hot_to_selfies",
    "سيلفي_وتيلس_ينكودينج_وتيلس_سيلفيس_إلى_ينكودينج": "selfies.utils.encoding_utils.selfies_to_encoding",
    "سيلفي_وتيلس_ينكودينج_وتيلس_ينكودينج_إلى_سيلفيس": "selfies.utils.encoding_utils.encoding_to_selfies",
    "سيلفي_يكسيبتيونس_ديكودير_خطأ": "selfies.exceptions.DecoderError",
    "سيلفي_يكسيبتيونس_سميليس_بارسير_خطأ": "selfies.exceptions.SMILESParserError",
    "سيلفي_يكسيبتيونس_ينكودير_خطأ": "selfies.exceptions.EncoderError",
}

SELFIES_CONSTS = {
}

IMPORT_MODULES = ['selfies', 'selfies.bond_constraints', 'selfies.compatibility', 'selfies.decoder', 'selfies.encoder', 'selfies.exceptions', 'selfies.grammar_rules', 'selfies.mol_graph', 'selfies.utils.encoding_utils', 'selfies.utils.matching_utils', 'selfies.utils.selfies_utils', 'selfies.utils.smiles_utils']
IMPORT_CHECK = r"(?<![\w.])(?:selfies)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SELFIES_HELP = [
    "# selfies - تمثيل الجزيئات لتعلم الآلة",
]

_SELFIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _selfies_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SELFIES_CONSTS:
        return SELFIES_CONSTS[word]
    if word in SELFIES_FUNCS:
        return SELFIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SELFIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SELFIES_TOKEN.sub(_selfies_replace, text)
