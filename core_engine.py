import os
import urllib.parse
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# 1. CẤU HÌNH KẾT NỐI
server_name = os.getenv("DB_SERVER", r"DESKTOP-VC503LR\SQLEXPRESS")
database_name = os.getenv("DB_NAME", "ShopTheThao")

odbc_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server_name};"
    f"DATABASE={database_name};"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

params = urllib.parse.quote_plus(odbc_str)
db_uri = f"mssql+pyodbc:///?odbc_connect={params}"

db = None
try:
    db = SQLDatabase.from_uri(db_uri)
    print(f"✅ KẾT NỐI DB {database_name} THÀNH CÔNG! ✅")
except Exception as e:
    print(f"❌ [CẢNH BÁO LỖI]: {e}")

# 2. CẤU HÌNH GEMINI API (Lõi AI)
os.environ["GOOGLE_API_KEY"] = os.getenv("API_KEY", "AIzaSyCSHEs_dIp_690FkvLdlaBbI1B3ufTpHzk")
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# 3. HÀM XỬ LÝ CHÍNH (Dùng Python thuần)
def clean_sql_query(query: str):
    query = query.replace("```sql", "").replace("```mssql", "").replace("```", "")
    query = query.replace("SQLQuery:", "").replace("SQL Query:", "")
    return query.strip()

def get_sql_and_data(user_question: str):
    if db is None:
        return "Lỗi hệ thống", "Chưa kết nối được SQL Server"
    
    clean_query = ""
    try:
        # Bước 1: Lấy schema
        table_info = db.get_table_info()
        
        # Bước 2: Tự ghép prompt bằng f-string của Python (Không cần PromptTemplate)
        final_prompt = f"""Bạn là chuyên gia SQL Server.
        Chỉ viết câu lệnh SQL Server hợp lệ (giới hạn tối đa 5 kết quả nếu cần).
        KHÔNG giải thích. KHÔNG thêm markdown.
        Database schema:
        {table_info}
        Câu hỏi: {user_question}"""
        
        # Bước 3: Gọi AI
        response = llm.invoke(final_prompt)
        sql_query = response.content
        
        # Bước 4: Chạy lệnh
        clean_query = clean_sql_query(sql_query)
        forbidden_words = ["DELETE", "UPDATE", "INSERT", "DROP", "ALTER", "TRUNCATE"] #Nếu câu lệnh có những nội dung này thì sẽ không tác động trực tiếp vào Database mà chỉ gợi ý câu lệnh
        if any(word in clean_query.upper() for word in forbidden_words):
            return clean_query, "⚠️ CẢNH BÁO: Đây là lệnh làm thay đổi dữ liệu. Để bảo vệ an toàn cho Database, hệ thống chỉ gợi ý câu lệnh SQL và KHÔNG thực thi lệnh này."
        result = db.run_no_throw(clean_query)
        
        return clean_query, result

    except Exception as e:
        return clean_query if clean_query else "Error", f"Lỗi: {str(e)}"