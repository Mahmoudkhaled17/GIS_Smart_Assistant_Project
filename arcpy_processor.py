import arcpy
import os

def process_gis_request(json_data):
    """
    هذه الدالة تستقبل الـ JSON وتقوم بتنفيذ عمليات ArcPy
    """
    location = json_data.get("location")
    crop = json_data.get("crop")
    analysis_type = json_data.get("analysis_type")
    
    # --- إعدادات المسارات (تحتاج لتعديل حسب جهازك) ---
    workspace = r"C:\GIS_Data\Project.gdb" # مثال لمسار قاعدة البيانات
    governorates_layer = "Egypt_Governorates"
    satellite_imagery = "Sentinel2_Latest"
    
    arcpy.env.workspace = workspace
    arcpy.env.overwriteOutput = True

    print(f"جاري العمل على منطقة: {location} لمحصول: {crop}")

    try:
        # 1. اختيار المحافظة المطلوبة (Select)
        query = f"NAME_AR = '{location}'"
        selected_area = arcpy.management.SelectLayerByAttribute(governorates_layer, "NEW_SELECTION", query)
        
        # 2. تنفيذ التحليل المطلوب
        if analysis_type == "health":
            print("جاري تحليل صحة المحاصيل (NDVI)...")
            # هنا نضع كود الـ Raster Calculator أو الـ Zonal Statistics
            # output = arcpy.ia.NDVI(satellite_imagery)
            
        elif analysis_type == "classification":
            print(f"جاري استخراج مساحات الـ {crop}...")
            # هنا نضع كود الـ Reclassify أو الـ Extract by Attributes
            
        return f"تم الانتهاء بنجاح! النتائج محفوظة في مجلد المخرجات."

    except Exception as e:
        return f"حدث خطأ أثناء المعالجة: {str(e)}"

# مثال للتشغيل
if __name__ == "__main__":
    # هذا المثال يحاكي ما سيصل من الـ AI
    sample_json = {
        "location": "المنوفية",
        "crop": "wheat",
        "analysis_type": "health"
    }
    print(process_gis_request(sample_json))
