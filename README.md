Last updated: 2026-12-04

# مكتبة usearch للغة APL

مكتبة usearch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `usearch`.

## التثبيت

```
عمار مكتبة تحميل usearch
```

أو من داخل مشروعك:

```apl
استورد usearch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `usearch`، فلازم تكون متسطبة:

```
pip install usearch
```

## الكلمات اللي بتضيفها

**139 عنصراً عربياً** (الدوال: 111، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسيرتش_بيناري_ماناجير` | `usearch.BinaryManager` | دالة |
| `وسيرتش_بيناري_ماناجير_جلب_بيناري_اسم` | `usearch.BinaryManager.get_binary_name` | دالة |
| `وسيرتش_بيناري_ماناجير_ديتيرمين_دونلود_دير` | `usearch.BinaryManager.determine_download_dir` | دالة |
| `وسيرتش_بيناري_ماناجير_ديتيرمين_دونلود_ورل` | `usearch.BinaryManager.determine_download_url` | دالة |
| `وسيرتش_بيناري_ماناجير_سقليت_فاوند_ور_دونلوديد` | `usearch.BinaryManager.sqlite_found_or_downloaded` | دالة |
| `وسيرتش_سقليت_مسار` | `usearch.sqlite_path` | دالة |
| `وسيرتش_فهرس_باتش_مطابقات` | `usearch.index.BatchMatches` | دالة |
| `وسيرتش_فهرس_باتش_مطابقات_إلى_قائمة` | `usearch.index.BatchMatches.to_list` | دالة |
| `وسيرتش_فهرس_باتش_مطابقات_عدد_مطابقات` | `usearch.index.BatchMatches.count_matches` | دالة |
| `وسيرتش_فهرس_باتش_مطابقات_متوسط_ريكال` | `usearch.index.BatchMatches.mean_recall` | دالة |
| `وسيرتش_فهرس_سيرتش` | `usearch.index.search` | دالة |
| `وسيرتش_فهرس_طابق` | `usearch.index.Match` | دالة |
| `وسيرتش_فهرس_طابق_إلى_صف` | `usearch.index.Match.to_tuple` | دالة |
| `وسيرتش_فهرس_فهرس` | `usearch.index.Index` | دالة |
| `وسيرتش_فهرس_فهرس_أضف` | `usearch.index.Index.add` | دالة |
| `وسيرتش_فهرس_فهرس_احذف` | `usearch.index.Index.remove` | دالة |
| `وسيرتش_فهرس_فهرس_اربط` | `usearch.index.Index.join` | دالة |
| `وسيرتش_فهرس_فهرس_امسح` | `usearch.index.Index.clear` | دالة |
| `وسيرتش_فهرس_فهرس_انسخ` | `usearch.index.Index.copy` | دالة |
| `وسيرتش_فهرس_فهرس_بيرويس_ديستانك` | `usearch.index.Index.pairwise_distance` | دالة |
| `وسيرتش_فهرس_فهرس_جلب` | `usearch.index.Index.get` | دالة |
| `وسيرتش_فهرس_فهرس_حمّل` | `usearch.index.Index.load` | دالة |
| `وسيرتش_فهرس_فهرس_ريستور` | `usearch.index.Index.restore` | دالة |
| `وسيرتش_فهرس_فهرس_ريسيت` | `usearch.index.Index.reset` | دالة |
| `وسيرتش_فهرس_فهرس_رينام` | `usearch.index.Index.rename` | دالة |
| `وسيرتش_فهرس_فهرس_ساف` | `usearch.index.Index.save` | دالة |
| `وسيرتش_فهرس_فهرس_سيرتش` | `usearch.index.Index.search` | دالة |
| `وسيرتش_فهرس_فهرس_عدد` | `usearch.index.Index.count` | دالة |
| `وسيرتش_فهرس_فهرس_عرض` | `usearch.index.Index.view` | دالة |
| `وسيرتش_فهرس_فهرس_كلوستير` | `usearch.index.Index.cluster` | دالة |
| `وسيرتش_فهرس_فهرس_ليفيل_إحصاءات` | `usearch.index.Index.level_stats` | دالة |
| `وسيرتش_فهرس_فهرس_ميتاداتا` | `usearch.index.Index.metadata` | دالة |
| `وسيرتش_فهرس_فهرس_يحتوي` | `usearch.index.Index.contains` | دالة |
| `وسيرتش_فهرس_كلوستيرينج` | `usearch.index.Clustering` | دالة |
| `وسيرتش_فهرس_كلوستيرينج_بلوت_سينترويدس_بوبولاريتي` | `usearch.index.Clustering.plot_centroids_popularity` | دالة |
| `وسيرتش_فهرس_كلوستيرينج_سوبكلوستير` | `usearch.index.Clustering.subcluster` | دالة |
| `وسيرتش_فهرس_كلوستيرينج_ميمبيرس_من` | `usearch.index.Clustering.members_of` | دالة |
| `وسيرتش_فهرس_كمينس` | `usearch.index.kmeans` | دالة |
| `وسيرتش_فهرس_كومبيليد_متري` | `usearch.index.CompiledMetric` | دالة |
| `وسيرتش_فهرس_مطابقات` | `usearch.index.Matches` | دالة |
| `وسيرتش_فهرس_مطابقات_إلى_قائمة` | `usearch.index.Matches.to_list` | دالة |
| `وسيرتش_فهرس_ينديكسيد_مفاتيح` | `usearch.index.IndexedKeys` | دالة |
| `وسيرتش_فهرس_ينديكسيس` | `usearch.index.Indexes` | دالة |
| `وسيرتش_فهرس_ينديكسيس_سيرتش` | `usearch.index.Indexes.search` | دالة |
| `وسيرتش_فهرس_ينديكسيس_ميرج` | `usearch.index.Indexes.merge` | دالة |
| `وسيرتش_فهرس_ينديكسيس_ميرج_مسار` | `usearch.index.Indexes.merge_path` | دالة |
| `وسيرتش_كومبيليد_سكالار_كيند` | `usearch.compiled.ScalarKind` | دالة |
| `وسيرتش_كومبيليد_فهرس` | `usearch.compiled.Index` | دالة |
| `وسيرتش_كومبيليد_فهرس_أضف_كثير` | `usearch.compiled.Index.add_many` | دالة |
| `وسيرتش_كومبيليد_فهرس_إحصاءات` | `usearch.compiled.IndexStats` | دالة |
| `وسيرتش_كومبيليد_فهرس_احذف_كثير` | `usearch.compiled.Index.remove_many` | دالة |
| `وسيرتش_كومبيليد_فهرس_احذف_واحد` | `usearch.compiled.Index.remove_one` | دالة |
| `وسيرتش_كومبيليد_فهرس_اربط` | `usearch.compiled.Index.join` | دالة |
| `وسيرتش_كومبيليد_فهرس_امسح` | `usearch.compiled.Index.clear` | دالة |
| `وسيرتش_كومبيليد_فهرس_انسخ` | `usearch.compiled.Index.copy` | دالة |
| `وسيرتش_كومبيليد_فهرس_بيرويس_ديستانسيس` | `usearch.compiled.Index.pairwise_distances` | دالة |
| `وسيرتش_كومبيليد_فهرس_بيرويس_ديستانك` | `usearch.compiled.Index.pairwise_distance` | دالة |
| `وسيرتش_كومبيليد_فهرس_تشانج_متري` | `usearch.compiled.Index.change_metric` | دالة |
| `وسيرتش_كومبيليد_فهرس_جلب_كثير` | `usearch.compiled.Index.get_many` | دالة |
| `وسيرتش_كومبيليد_فهرس_جلب_مفاتيح_عند_وفسيتس` | `usearch.compiled.Index.get_keys_at_offsets` | دالة |
| `وسيرتش_كومبيليد_فهرس_جلب_مفاتيح_ين_شريحة` | `usearch.compiled.Index.get_keys_in_slice` | دالة |
| `وسيرتش_كومبيليد_فهرس_جلب_مفتاح_عند_وفسيت` | `usearch.compiled.Index.get_key_at_offset` | دالة |
| `وسيرتش_كومبيليد_فهرس_حمّل_فهرس_فروم_بوفير` | `usearch.compiled.Index.load_index_from_buffer` | دالة |
| `وسيرتش_كومبيليد_فهرس_حمّل_فهرس_فروم_مسار` | `usearch.compiled.Index.load_index_from_path` | دالة |
| `وسيرتش_كومبيليد_فهرس_ريسيت` | `usearch.compiled.Index.reset` | دالة |
| `وسيرتش_كومبيليد_فهرس_رينام_كثير_إلى_كثير` | `usearch.compiled.Index.rename_many_to_many` | دالة |
| `وسيرتش_كومبيليد_فهرس_رينام_كثير_إلى_واحد` | `usearch.compiled.Index.rename_many_to_one` | دالة |
| `وسيرتش_كومبيليد_فهرس_رينام_واحد_إلى_واحد` | `usearch.compiled.Index.rename_one_to_one` | دالة |
| `وسيرتش_كومبيليد_فهرس_ساف_فهرس_إلى_بوفير` | `usearch.compiled.Index.save_index_to_buffer` | دالة |
| `وسيرتش_كومبيليد_فهرس_ساف_فهرس_إلى_مسار` | `usearch.compiled.Index.save_index_to_path` | دالة |
| `وسيرتش_كومبيليد_فهرس_سيرتش_كثير` | `usearch.compiled.Index.search_many` | دالة |
| `وسيرتش_كومبيليد_فهرس_عدد_كثير` | `usearch.compiled.Index.count_many` | دالة |
| `وسيرتش_كومبيليد_فهرس_عدد_واحد` | `usearch.compiled.Index.count_one` | دالة |
| `وسيرتش_كومبيليد_فهرس_عرض_فهرس_فروم_بوفير` | `usearch.compiled.Index.view_index_from_buffer` | دالة |
| `وسيرتش_كومبيليد_فهرس_عرض_فهرس_فروم_مسار` | `usearch.compiled.Index.view_index_from_path` | دالة |
| `وسيرتش_كومبيليد_فهرس_كلوستير_فيكتورس` | `usearch.compiled.Index.cluster_vectors` | دالة |
| `وسيرتش_كومبيليد_فهرس_كلوستير_مفاتيح` | `usearch.compiled.Index.cluster_keys` | دالة |
| `وسيرتش_كومبيليد_فهرس_كومباكت` | `usearch.compiled.Index.compact` | دالة |
| `وسيرتش_كومبيليد_فهرس_ليفيل_إحصاءات` | `usearch.compiled.Index.level_stats` | دالة |
| `وسيرتش_كومبيليد_فهرس_يحتوي_كثير` | `usearch.compiled.Index.contains_many` | دالة |
| `وسيرتش_كومبيليد_فهرس_يحتوي_واحد` | `usearch.compiled.Index.contains_one` | دالة |
| `وسيرتش_كومبيليد_متري_سيجناتور` | `usearch.compiled.MetricSignature` | دالة |
| `وسيرتش_كومبيليد_متري_كيند` | `usearch.compiled.MetricKind` | دالة |
| `وسيرتش_كومبيليد_ينديكسيس` | `usearch.compiled.Indexes` | دالة |
| `وسيرتش_كومبيليد_ينديكسيس_سيرتش_كثير` | `usearch.compiled.Indexes.search_many` | دالة |
| `وسيرتش_كومبيليد_ينديكسيس_ميرج` | `usearch.compiled.Indexes.merge` | دالة |
| `وسيرتش_كومبيليد_ينديكسيس_ميرج_باثس` | `usearch.compiled.Indexes.merge_paths` | دالة |
| `وسيرتش_نومبا_جيت` | `usearch.numba.jit` | دالة |
| `وسيرتش_يفال_أضف_تاسك` | `usearch.eval.AddTask` | دالة |
| `وسيرتش_يفال_أضف_تاسك_سليسيس` | `usearch.eval.AddTask.slices` | دالة |
| `وسيرتش_يفال_أضف_تاسك_كلوستيرس` | `usearch.eval.AddTask.clusters` | دالة |
| `وسيرتش_يفال_أضف_تاسك_ينبلاك_شوفل` | `usearch.eval.AddTask.inplace_shuffle` | دالة |
| `وسيرتش_يفال_تاسك_نتيجة` | `usearch.eval.TaskResult` | دالة |
| `وسيرتش_يفال_داتاسيت` | `usearch.eval.Dataset` | دالة |
| `وسيرتش_يفال_داتاسيت_بويلد` | `usearch.eval.Dataset.build` | دالة |
| `وسيرتش_يفال_داتاسيت_كروب_نيغبورس` | `usearch.eval.Dataset.crop_neighbors` | دالة |
| `وسيرتش_يفال_دكج` | `usearch.eval.dcg` | دالة |
| `وسيرتش_يفال_ريليفانك` | `usearch.eval.relevance` | دالة |
| `وسيرتش_يفال_سيرتش_إحصاءات` | `usearch.eval.SearchStats` | دالة |
| `وسيرتش_يفال_سيرتش_تاسك` | `usearch.eval.SearchTask` | دالة |
| `وسيرتش_يفال_سيرتش_تاسك_سليسيس` | `usearch.eval.SearchTask.slices` | دالة |
| `وسيرتش_يفال_سيلف_ريكال` | `usearch.eval.self_recall` | دالة |
| `وسيرتش_يفال_عشوائي_فيكتورس` | `usearch.eval.random_vectors` | دالة |
| `وسيرتش_يفال_ميسور_ثوانٍ` | `usearch.eval.measure_seconds` | دالة |
| `وسيرتش_يفال_ندكج` | `usearch.eval.ndcg` | دالة |
| `وسيرتش_يفال_يفالواتيون` | `usearch.eval.Evaluation` | دالة |
| `وسيرتش_يفال_يفالواتيون_فور_داتاسيت` | `usearch.eval.Evaluation.for_dataset` | دالة |
| `وسيرتش_يو_جويس_نومبي_دتيب_فروم_فيلينام` | `usearch.io.guess_numpy_dtype_from_filename` | دالة |
| `وسيرتش_يو_حمّل_ماتريكس` | `usearch.io.load_matrix` | دالة |
| `وسيرتش_يو_ساف_ماتريكس` | `usearch.io.save_matrix` | دالة |
| `وسيرتش_يو_نومبي_سكالار_حجم` | `usearch.io.numpy_scalar_size` | دالة |
| `وسيرتش_USES_سيمسيمد` | `usearch.USES_SIMSIMD` | ثابت |
| `وسيرتش_USES_سيمسيمد_ديناميك_ديسباتش` | `usearch.USES_SIMSIMD_DYNAMIC_DISPATCH` | ثابت |
| `وسيرتش_USES_نومكونج` | `usearch.USES_NUMKONG` | ثابت |
| `وسيرتش_USES_نومكونج_ديناميك_ديسباتش` | `usearch.USES_NUMKONG_DYNAMIC_DISPATCH` | ثابت |
| `وسيرتش_USES_وبينمب` | `usearch.USES_OPENMP` | ثابت |
| `وسيرتش_افتراضي_كونيكتيفيتي` | `usearch.DEFAULT_CONNECTIVITY` | ثابت |
| `وسيرتش_افتراضي_يكسبانسيون_ADD` | `usearch.DEFAULT_EXPANSION_ADD` | ثابت |
| `وسيرتش_افتراضي_يكسبانسيون_سيرتش` | `usearch.DEFAULT_EXPANSION_SEARCH` | ثابت |
| `وسيرتش_فهرس_USES_سيمسيمد` | `usearch.index.USES_SIMSIMD` | ثابت |
| `وسيرتش_فهرس_USES_نومكونج` | `usearch.index.USES_NUMKONG` | ثابت |
| `وسيرتش_فهرس_USES_وبينمب` | `usearch.index.USES_OPENMP` | ثابت |
| `وسيرتش_فهرس_افتراضي_كونيكتيفيتي` | `usearch.index.DEFAULT_CONNECTIVITY` | ثابت |
| `وسيرتش_فهرس_افتراضي_يكسبانسيون_ADD` | `usearch.index.DEFAULT_EXPANSION_ADD` | ثابت |
| `وسيرتش_فهرس_افتراضي_يكسبانسيون_سيرتش` | `usearch.index.DEFAULT_EXPANSION_SEARCH` | ثابت |
| `وسيرتش_فيرسيون_MAJOR` | `usearch.VERSION_MAJOR` | ثابت |
| `وسيرتش_فيرسيون_MINOR` | `usearch.VERSION_MINOR` | ثابت |
| `وسيرتش_فيرسيون_PATCH` | `usearch.VERSION_PATCH` | ثابت |
| `وسيرتش_كومبيليد_USES_سيمسيمد` | `usearch.compiled.USES_SIMSIMD` | ثابت |
| `وسيرتش_كومبيليد_USES_سيمسيمد_ديناميك_ديسباتش` | `usearch.compiled.USES_SIMSIMD_DYNAMIC_DISPATCH` | ثابت |
| `وسيرتش_كومبيليد_USES_نومكونج` | `usearch.compiled.USES_NUMKONG` | ثابت |
| `وسيرتش_كومبيليد_USES_نومكونج_ديناميك_ديسباتش` | `usearch.compiled.USES_NUMKONG_DYNAMIC_DISPATCH` | ثابت |
| `وسيرتش_كومبيليد_USES_وبينمب` | `usearch.compiled.USES_OPENMP` | ثابت |
| `وسيرتش_كومبيليد_افتراضي_كونيكتيفيتي` | `usearch.compiled.DEFAULT_CONNECTIVITY` | ثابت |
| `وسيرتش_كومبيليد_افتراضي_يكسبانسيون_ADD` | `usearch.compiled.DEFAULT_EXPANSION_ADD` | ثابت |
| `وسيرتش_كومبيليد_افتراضي_يكسبانسيون_سيرتش` | `usearch.compiled.DEFAULT_EXPANSION_SEARCH` | ثابت |
| `وسيرتش_كومبيليد_فيرسيون_MAJOR` | `usearch.compiled.VERSION_MAJOR` | ثابت |
| `وسيرتش_كومبيليد_فيرسيون_MINOR` | `usearch.compiled.VERSION_MINOR` | ثابت |
| `وسيرتش_كومبيليد_فيرسيون_PATCH` | `usearch.compiled.VERSION_PATCH` | ثابت |
