# مكتبة selfies للغة APL

تمثيل الجزيئات لتعلم الآلة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `selfies`.

## التثبيت

```
عمار مكتبة تحميل selfies
```

أو من داخل مشروعك:

```apl
استورد selfies
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `selfies`، فلازم تكون متسطبة:

```
pip install selfies
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 57، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيلفي_بوند_كونسترينتس_جلب_بريسيت_كونسترينتس` | `selfies.bond_constraints.get_preset_constraints` | دالة |
| `سيلفي_بوند_كونسترينتس_جلب_سيمانتيك_كونسترينتس` | `selfies.bond_constraints.get_semantic_constraints` | دالة |
| `سيلفي_بوند_كونسترينتس_ضبط_سيمانتيك_كونسترينتس` | `selfies.bond_constraints.set_semantic_constraints` | دالة |
| `سيلفي_جرامار_روليس_التالي_اتوم_حالة` | `selfies.grammar_rules.next_atom_state` | دالة |
| `سيلفي_جرامار_روليس_التالي_برانتش_حالة` | `selfies.grammar_rules.next_branch_state` | دالة |
| `سيلفي_جرامار_روليس_التالي_رينج_حالة` | `selfies.grammar_rules.next_ring_state` | دالة |
| `سيلفي_جرامار_روليس_بروسيس_اتوم_سيمبول` | `selfies.grammar_rules.process_atom_symbol` | دالة |
| `سيلفي_جرامار_روليس_بروسيس_برانتش_سيمبول` | `selfies.grammar_rules.process_branch_symbol` | دالة |
| `سيلفي_جرامار_روليس_بروسيس_رينج_سيمبول` | `selfies.grammar_rules.process_ring_symbol` | دالة |
| `سيلفي_جرامار_روليس_جلب_سيلفيس_فروم_فهرس` | `selfies.grammar_rules.get_selfies_from_index` | دالة |
| `سيلفي_جرامار_روليس_جلب_فهرس_فروم_سيلفيس` | `selfies.grammar_rules.get_index_from_selfies` | دالة |
| `سيلفي_كومباتيبيليتي_موديرنيز_سيمبول` | `selfies.compatibility.modernize_symbol` | دالة |
| `سيلفي_مول_جراف_اتريبوتيون` | `selfies.mol_graph.Attribution` | دالة |
| `سيلفي_مول_جراف_اتريبوتيون_طبّق` | `selfies.mol_graph.AttributionMap` | دالة |
| `سيلفي_مول_جراف_اتوم` | `selfies.mol_graph.Atom` | دالة |
| `سيلفي_مول_جراف_اتوم_ينفيرت_تشيراليتي` | `selfies.mol_graph.Atom.invert_chirality` | دالة |
| `سيلفي_مول_جراف_ديريكتيد_بوند` | `selfies.mol_graph.DirectedBond` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف` | `selfies.mol_graph.MolecularGraph` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_أضف_اتريبوتيون` | `selfies.mol_graph.MolecularGraph.add_attribution` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_أضف_اتوم` | `selfies.mol_graph.MolecularGraph.add_atom` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_أضف_بلاسيهولدير_بوند` | `selfies.mol_graph.MolecularGraph.add_placeholder_bond` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_أضف_بوند` | `selfies.mol_graph.MolecularGraph.add_bond` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_أضف_رينج_بوند` | `selfies.mol_graph.MolecularGraph.add_ring_bond` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_جلب_اتريبوتيون` | `selfies.mol_graph.MolecularGraph.get_attribution` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_جلب_اتوم` | `selfies.mol_graph.MolecularGraph.get_atom` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_جلب_اتومس` | `selfies.mol_graph.MolecularGraph.get_atoms` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_جلب_اوت_ديربوندس` | `selfies.mol_graph.MolecularGraph.get_out_dirbonds` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_جلب_بوند_عدد` | `selfies.mol_graph.MolecularGraph.get_bond_count` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_جلب_ديربوند` | `selfies.mol_graph.MolecularGraph.get_dirbond` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_جلب_روتس` | `selfies.mol_graph.MolecularGraph.get_roots` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_حدّث_بوند_وردير` | `selfies.mol_graph.MolecularGraph.update_bond_order` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_كيكوليز` | `selfies.mol_graph.MolecularGraph.kekulize` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_يس_كيكوليزيد` | `selfies.mol_graph.MolecularGraph.is_kekulized` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_يملك_اوت_رينج_بوند` | `selfies.mol_graph.MolecularGraph.has_out_ring_bond` | دالة |
| `سيلفي_مول_جراف_موليكولار_جراف_يملك_بوند` | `selfies.mol_graph.MolecularGraph.has_bond` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_اتوم_إلى_سميليس` | `selfies.utils.smiles_utils.atom_to_smiles` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_بوند_إلى_سميليس` | `selfies.utils.smiles_utils.bond_to_smiles` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_توكينيز_سميليس` | `selfies.utils.smiles_utils.tokenize_smiles` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_سميليس_إلى_اتوم` | `selfies.utils.smiles_utils.smiles_to_atom` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_سميليس_إلى_بوند` | `selfies.utils.smiles_utils.smiles_to_bond` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_سميليس_إلى_مول` | `selfies.utils.smiles_utils.smiles_to_mol` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين` | `selfies.utils.smiles_utils.SMILESToken` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين_أنواع` | `selfies.utils.smiles_utils.SMILESTokenTypes` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين_يكستراكت_بوند_حرف` | `selfies.utils.smiles_utils.SMILESToken.extract_bond_char` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_سميليس_توكين_يكستراكت_سيمبول` | `selfies.utils.smiles_utils.SMILESToken.extract_symbol` | دالة |
| `سيلفي_وتيلس_سميليس_وتيلس_مول_إلى_سميليس` | `selfies.utils.smiles_utils.mol_to_smiles` | دالة |
| `سيلفي_وتيلس_سيلفيس_وتيلس_جلب_الفابيت_فروم_سيلفيس` | `selfies.utils.selfies_utils.get_alphabet_from_selfies` | دالة |
| `سيلفي_وتيلس_سيلفيس_وتيلس_طول_سيلفيس` | `selfies.utils.selfies_utils.len_selfies` | دالة |
| `سيلفي_وتيلس_سيلفيس_وتيلس_قسّم_سيلفيس` | `selfies.utils.selfies_utils.split_selfies` | دالة |
| `سيلفي_وتيلس_ماتشينج_وتيلس_جد_بيرفيكت_ماتشينج` | `selfies.utils.matching_utils.find_perfect_matching` | دالة |
| `سيلفي_وتيلس_ينكودينج_وتيلس_باتش_سيلفيس_إلى_فلات_هوت` | `selfies.utils.encoding_utils.batch_selfies_to_flat_hot` | دالة |
| `سيلفي_وتيلس_ينكودينج_وتيلس_باتش_فلات_هوت_إلى_سيلفيس` | `selfies.utils.encoding_utils.batch_flat_hot_to_selfies` | دالة |
| `سيلفي_وتيلس_ينكودينج_وتيلس_سيلفيس_إلى_ينكودينج` | `selfies.utils.encoding_utils.selfies_to_encoding` | دالة |
| `سيلفي_وتيلس_ينكودينج_وتيلس_ينكودينج_إلى_سيلفيس` | `selfies.utils.encoding_utils.encoding_to_selfies` | دالة |
| `سيلفي_يكسيبتيونس_ديكودير_خطأ` | `selfies.exceptions.DecoderError` | دالة |
| `سيلفي_يكسيبتيونس_سميليس_بارسير_خطأ` | `selfies.exceptions.SMILESParserError` | دالة |
| `سيلفي_يكسيبتيونس_ينكودير_خطأ` | `selfies.exceptions.EncoderError` | دالة |
