employess_list = [
  {
    'id': 101,
    'name': "Vũ Xuân Bách",
    'salary': 12000.0
  }
]

while True :
  choice = input("""\n====================================================
         QUẢN LÝ NHÂN SỰ - STAFF MANAGER
====================================================
    1. Thêm nhân viên mới
    2. Danh sách nhân viên
    3. Tìm kiêm nhân viên (theo mã)
    4. Xóa nhân viên khỏi hệ thông
    5. Thoat chương trinh
====================================================
Nhập lựa chọn của bạn (1-5):_ """)
  
  if choice.strip() == '' :
    print("   Không được để trống")
    continue
  try:
    choice = int(choice)
  except ValueError :
    print("    Vui lòng nhập số nguyên")
    continue
  
  match choice :
    case 1 :
      if not employess_list :
        new_id = 101 
      else :
        max_id = 0 
        for value in employess_list :
          if value['id'] > max_id :
            max_id = value["id"]
        
        new_id = max_id + 1 
        
      while True :
        new_name = input("Nhập tên nhân viên mới: ").strip().title()
        if new_name == "" :
          print("    TÊN KHÔNG ĐƯỢC ĐỂ TRỐNG")
          continue
        break
      
      while True:
        salary_new = input("Nhập mức lương của nhân viên mới: ").strip()
        if salary_new == "" :
          print("Lương không được để trống")
          continue
        
        try :
          salary_new = float(salary_new)
        except ValueError :
          print("Vui lòng nhập số")
          continue
        
        if salary_new <= 0 :
          print("Mức lương phải là số dương ")
          
        break
      
      employess_new =   {
        'id': new_id,
        'name': new_name,
        'salary': salary_new
      }
      
      employess_list.append(employess_new)
      print(f"Thêm nhân viên thành công! ID: [{new_id}]")
    case 2 :
      if not employess_list :
        print("Chưa có dữ liệu nhân sự !")
        break
      
      print(f"\n{'ID':<7} | {'TÊN NHÂN VIÊN':<20} | {'MỨC LƯƠNG':<15}")
      print(f"-" * 42)
      for value in employess_list :
        print(f"{value['id']:<7} | {value['name']:<20} | {value['salary']:<15}")
        
    case 3 :
      while True :
        search_id = input("Nhập ID cần tìm kiếm: ").strip()
        if search_id == "" :
          print("ID không được để trống !!!")
          continue
        try :
          search_id = int(search_id)
        except ValueError :
          print("Vui lòng nhập định dạng số nguyên")
          continue
        break
      found = False
      for index , value in enumerate(employess_list) :
        if value["id"] == search_id :
          found = True
          print(f'{employess_list[index]}')
          break
      
      if not found :
        print(f"Không tìm thấy nhân viên có ID [{search_id}]!")
    case 4 :
      while True :
        delete_id = input("Nhập ID cần xóa: ").strip()
        if delete_id == "" :
          print("ID không được để trống !!!")
          continue
        try :
          delete_id = int(delete_id)
        except ValueError :
          print("Vui lòng nhập định dạng số nguyên")
          continue
        break
      
      found = False
      for index , value in enumerate(employess_list) :
        if value["id"] == delete_id :
          found = True
          employess_list.pop(index)
          print(f"Đã xóa nhân viên ID [{delete_id}] thành công")
          break
      
      if not found :
        print(f"Không tìm thấy nhân viên để xóa!")
    case 5 :
      print("Thoát")
      break
    case _ :
      print("Vui lòng chọn chức năng từ 1 đến 5")