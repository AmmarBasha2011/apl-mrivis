# مكتبة mrivis للغة APL

مكتبة mrivis للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mrivis`.

## التثبيت

```
عمار مكتبة تحميل mrivis
```

أو من داخل مشروعك:

```apl
استورد mrivis
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mrivis`، فلازم تكون متسطبة:

```
pip install mrivis
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 55، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مريفيس_أساس_شريحة_بيكير` | `mrivis.base.SlicePicker` | دالة |
| `مريفيس_أساس_شريحة_بيكير_جلب_سليسيس` | `mrivis.base.SlicePicker.get_slices` | دالة |
| `مريفيس_أساس_شريحة_بيكير_جلب_سليسيس_مولتي` | `mrivis.base.SlicePicker.get_slices_multi` | دالة |
| `مريفيس_أساس_شريحة_بيكير_جلب_شريحة_ينديسيس` | `mrivis.base.SlicePicker.get_slice_indices` | دالة |
| `مريفيس_أساس_شريحة_بيكير_ساف_اس_جيف` | `mrivis.base.SlicePicker.save_as_gif` | دالة |
| `مريفيس_أساس_كاربيت` | `mrivis.base.Carpet` | دالة |
| `مريفيس_أساس_كاربيت_ساف` | `mrivis.base.Carpet.save` | دالة |
| `مريفيس_أساس_كاربيت_شو` | `mrivis.base.Carpet.show` | دالة |
| `مريفيس_أساس_كاربيت_كلوستير_روس_ين_روي` | `mrivis.base.Carpet.cluster_rows_in_roi` | دالة |
| `مريفيس_أساس_كولاج` | `mrivis.base.Collage` | دالة |
| `مريفيس_أساس_كولاج_اتاتش` | `mrivis.base.Collage.attach` | دالة |
| `مريفيس_أساس_كولاج_امسح` | `mrivis.base.Collage.clear` | دالة |
| `مريفيس_أساس_كولاج_ترانسفورم_اند_اتاتش` | `mrivis.base.Collage.transform_and_attach` | دالة |
| `مريفيس_أساس_كولاج_ساف` | `mrivis.base.Collage.save` | دالة |
| `مريفيس_أساس_كولاج_شو` | `mrivis.base.Collage.show` | دالة |
| `مريفيس_أساس_كولاج_هيد` | `mrivis.base.Collage.hide` | دالة |
| `مريفيس_أساس_ميد_كولاج` | `mrivis.base.MidCollage` | دالة |
| `مريفيس_أساس_ميدل_شريحة_بيكير` | `mrivis.base.MiddleSlicePicker` | دالة |
| `مريفيس_كولور_مابس_جلب_فريسورفير_سوبكورتيكال_LUT` | `mrivis.color_maps.get_freesurfer_subcortical_LUT` | دالة |
| `مريفيس_كولور_مابس_جلب_فريسورفير_كماب` | `mrivis.color_maps.get_freesurfer_cmap` | دالة |
| `مريفيس_كولور_مابس_جلب_فريسورفير_كورتيكال_LUT` | `mrivis.color_maps.get_freesurfer_cortical_LUT` | دالة |
| `مريفيس_وتيلس_اقرأ_يماج` | `mrivis.utils.read_image` | دالة |
| `مريفيس_وتيلس_بيك_سليسيس` | `mrivis.utils.pick_slices` | دالة |
| `مريفيس_وتيلس_تشيك_باتش_حجم` | `mrivis.utils.check_patch_size` | دالة |
| `مريفيس_وتيلس_تشيك_بارامس` | `mrivis.utils.check_params` | دالة |
| `مريفيس_وتيلس_تشيك_باوندينج_ريكت` | `mrivis.utils.check_bounding_rect` | دالة |
| `مريفيس_وتيلس_تشيك_صحيح` | `mrivis.utils.check_int` | دالة |
| `مريفيس_وتيلس_تشيك_عروض` | `mrivis.utils.check_views` | دالة |
| `مريفيس_وتيلس_تشيك_ماتشينج_ديمس` | `mrivis.utils.check_matching_dims` | دالة |
| `مريفيس_وتيلس_تشيك_نوم_سليسيس` | `mrivis.utils.check_num_slices` | دالة |
| `مريفيس_وتيلس_تشيك_يماج_هل_3_د` | `mrivis.utils.check_image_is_3d` | دالة |
| `مريفيس_وتيلس_تشيك_يماج_هل_4_د` | `mrivis.utils.check_image_is_4d` | دالة |
| `مريفيس_وتيلس_ثريشولد_يماج` | `mrivis.utils.threshold_image` | دالة |
| `مريفيس_وتيلس_جلب_اكسيس` | `mrivis.utils.get_axis` | دالة |
| `مريفيس_وتيلس_حمّل_يماج_فروم_ديسك` | `mrivis.utils.load_image_from_disk` | دالة |
| `مريفيس_وتيلس_ديف_كولورماب` | `mrivis.utils.diff_colormap` | دالة |
| `مريفيس_وتيلس_رو_ويس_ريسكال` | `mrivis.utils.row_wise_rescale` | دالة |
| `مريفيس_وتيلس_ساف_فيجور` | `mrivis.utils.save_figure` | دالة |
| `مريفيس_وتيلس_سكال_0_إلى_1` | `mrivis.utils.scale_0to1` | دالة |
| `مريفيس_وتيلس_سكال_يماجيس_0_إلى_1` | `mrivis.utils.scale_images_0to1` | دالة |
| `مريفيس_وتيلس_فيريفي_سامبلير` | `mrivis.utils.verify_sampler` | دالة |
| `مريفيس_وتيلس_كروب_2_ديماج` | `mrivis.utils.crop_2dimage` | دالة |
| `مريفيس_وتيلس_كروب_3_ديماج` | `mrivis.utils.crop_3dimage` | دالة |
| `مريفيس_وتيلس_كروب_إلى_سيج_يكستينتس` | `mrivis.utils.crop_to_seg_extents` | دالة |
| `مريفيس_وتيلس_كروب_إلى_يكستينتس` | `mrivis.utils.crop_to_extents` | دالة |
| `مريفيس_وتيلس_كروب_كوردس` | `mrivis.utils.crop_coords` | دالة |
| `مريفيس_وتيلس_كروب_يماج` | `mrivis.utils.crop_image` | دالة |
| `مريفيس_وركفلو_اسيج_عند_مري` | `mrivis.workflow.aseg_on_mri` | دالة |
| `مريفيس_وركفلو_تشيك_ريسكالينج` | `mrivis.workflow.check_rescaling` | دالة |
| `مريفيس_وركفلو_تشيك_ريسكالينج_كولاج` | `mrivis.workflow.check_rescaling_collage` | دالة |
| `مريفيس_وركفلو_تشيك_يماجيس` | `mrivis.workflow.check_images` | دالة |
| `مريفيس_وركفلو_تشيكيربورد` | `mrivis.workflow.checkerboard` | دالة |
| `مريفيس_وركفلو_فوكسيلويس_ديف` | `mrivis.workflow.voxelwise_diff` | دالة |
| `مريفيس_وركفلو_كلي_شغّل` | `mrivis.workflow.cli_run` | دالة |
| `مريفيس_وركفلو_كولور_ميكس` | `mrivis.workflow.color_mix` | دالة |
