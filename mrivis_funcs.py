"""مولّد تلقائياً — مكتبة mrivis لـ APL.

مكتبة mrivis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mrivis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MRIVIS_FUNCS = {
    "مريفيس_أساس_شريحة_بيكير": "mrivis.base.SlicePicker",
    "مريفيس_أساس_شريحة_بيكير_جلب_سليسيس": "mrivis.base.SlicePicker.get_slices",
    "مريفيس_أساس_شريحة_بيكير_جلب_سليسيس_مولتي": "mrivis.base.SlicePicker.get_slices_multi",
    "مريفيس_أساس_شريحة_بيكير_جلب_شريحة_ينديسيس": "mrivis.base.SlicePicker.get_slice_indices",
    "مريفيس_أساس_شريحة_بيكير_ساف_اس_جيف": "mrivis.base.SlicePicker.save_as_gif",
    "مريفيس_أساس_كاربيت": "mrivis.base.Carpet",
    "مريفيس_أساس_كاربيت_ساف": "mrivis.base.Carpet.save",
    "مريفيس_أساس_كاربيت_شو": "mrivis.base.Carpet.show",
    "مريفيس_أساس_كاربيت_كلوستير_روس_ين_روي": "mrivis.base.Carpet.cluster_rows_in_roi",
    "مريفيس_أساس_كولاج": "mrivis.base.Collage",
    "مريفيس_أساس_كولاج_اتاتش": "mrivis.base.Collage.attach",
    "مريفيس_أساس_كولاج_امسح": "mrivis.base.Collage.clear",
    "مريفيس_أساس_كولاج_ترانسفورم_اند_اتاتش": "mrivis.base.Collage.transform_and_attach",
    "مريفيس_أساس_كولاج_ساف": "mrivis.base.Collage.save",
    "مريفيس_أساس_كولاج_شو": "mrivis.base.Collage.show",
    "مريفيس_أساس_كولاج_هيد": "mrivis.base.Collage.hide",
    "مريفيس_أساس_ميد_كولاج": "mrivis.base.MidCollage",
    "مريفيس_أساس_ميدل_شريحة_بيكير": "mrivis.base.MiddleSlicePicker",
    "مريفيس_كولور_مابس_جلب_فريسورفير_سوبكورتيكال_LUT": "mrivis.color_maps.get_freesurfer_subcortical_LUT",
    "مريفيس_كولور_مابس_جلب_فريسورفير_كماب": "mrivis.color_maps.get_freesurfer_cmap",
    "مريفيس_كولور_مابس_جلب_فريسورفير_كورتيكال_LUT": "mrivis.color_maps.get_freesurfer_cortical_LUT",
    "مريفيس_وتيلس_اقرأ_يماج": "mrivis.utils.read_image",
    "مريفيس_وتيلس_بيك_سليسيس": "mrivis.utils.pick_slices",
    "مريفيس_وتيلس_تشيك_باتش_حجم": "mrivis.utils.check_patch_size",
    "مريفيس_وتيلس_تشيك_بارامس": "mrivis.utils.check_params",
    "مريفيس_وتيلس_تشيك_باوندينج_ريكت": "mrivis.utils.check_bounding_rect",
    "مريفيس_وتيلس_تشيك_صحيح": "mrivis.utils.check_int",
    "مريفيس_وتيلس_تشيك_عروض": "mrivis.utils.check_views",
    "مريفيس_وتيلس_تشيك_ماتشينج_ديمس": "mrivis.utils.check_matching_dims",
    "مريفيس_وتيلس_تشيك_نوم_سليسيس": "mrivis.utils.check_num_slices",
    "مريفيس_وتيلس_تشيك_يماج_هل_3_د": "mrivis.utils.check_image_is_3d",
    "مريفيس_وتيلس_تشيك_يماج_هل_4_د": "mrivis.utils.check_image_is_4d",
    "مريفيس_وتيلس_ثريشولد_يماج": "mrivis.utils.threshold_image",
    "مريفيس_وتيلس_جلب_اكسيس": "mrivis.utils.get_axis",
    "مريفيس_وتيلس_حمّل_يماج_فروم_ديسك": "mrivis.utils.load_image_from_disk",
    "مريفيس_وتيلس_ديف_كولورماب": "mrivis.utils.diff_colormap",
    "مريفيس_وتيلس_رو_ويس_ريسكال": "mrivis.utils.row_wise_rescale",
    "مريفيس_وتيلس_ساف_فيجور": "mrivis.utils.save_figure",
    "مريفيس_وتيلس_سكال_0_إلى_1": "mrivis.utils.scale_0to1",
    "مريفيس_وتيلس_سكال_يماجيس_0_إلى_1": "mrivis.utils.scale_images_0to1",
    "مريفيس_وتيلس_فيريفي_سامبلير": "mrivis.utils.verify_sampler",
    "مريفيس_وتيلس_كروب_2_ديماج": "mrivis.utils.crop_2dimage",
    "مريفيس_وتيلس_كروب_3_ديماج": "mrivis.utils.crop_3dimage",
    "مريفيس_وتيلس_كروب_إلى_سيج_يكستينتس": "mrivis.utils.crop_to_seg_extents",
    "مريفيس_وتيلس_كروب_إلى_يكستينتس": "mrivis.utils.crop_to_extents",
    "مريفيس_وتيلس_كروب_كوردس": "mrivis.utils.crop_coords",
    "مريفيس_وتيلس_كروب_يماج": "mrivis.utils.crop_image",
    "مريفيس_وركفلو_اسيج_عند_مري": "mrivis.workflow.aseg_on_mri",
    "مريفيس_وركفلو_تشيك_ريسكالينج": "mrivis.workflow.check_rescaling",
    "مريفيس_وركفلو_تشيك_ريسكالينج_كولاج": "mrivis.workflow.check_rescaling_collage",
    "مريفيس_وركفلو_تشيك_يماجيس": "mrivis.workflow.check_images",
    "مريفيس_وركفلو_تشيكيربورد": "mrivis.workflow.checkerboard",
    "مريفيس_وركفلو_فوكسيلويس_ديف": "mrivis.workflow.voxelwise_diff",
    "مريفيس_وركفلو_كلي_شغّل": "mrivis.workflow.cli_run",
    "مريفيس_وركفلو_كولور_ميكس": "mrivis.workflow.color_mix",
}

MRIVIS_CONSTS = {
}

IMPORT_MODULES = ['mrivis', 'mrivis.base', 'mrivis.color_maps', 'mrivis.utils', 'mrivis.workflow']
IMPORT_CHECK = r"(?<![\w.])(?:mrivis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MRIVIS_HELP = [
    "# mrivis - مكتبة mrivis للغة APL",
]

_MRIVIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mrivis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MRIVIS_CONSTS:
        return MRIVIS_CONSTS[word]
    if word in MRIVIS_FUNCS:
        return MRIVIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MRIVIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MRIVIS_TOKEN.sub(_mrivis_replace, text)
