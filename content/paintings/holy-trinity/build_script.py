"""Kịch bản Socratic: Chúa Ba Ngôi (Masaccio). Chạy: python content/paintings/holy-trinity/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Holy Trinity (Masaccio)"
BRIEF = {
 "title_vi": "Chúa Ba Ngôi", "artist_vi": "Masaccio", "painting_type": "religious",
 "figure_terms": "các nhân vật",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Thập giá và nhân vật phía sau", "short": "Thập giá và nhân vật phía sau",
   "keywords": ["thập giá", "người râu trắng", "chim bồ câu", "phía sau", "ở giữa"]},
  {"id": "BRANCH_2B", "title": "Trần vòm kẻ ô", "short": "Trần vòm kẻ ô",
   "keywords": ["trần vòm", "ô vuông", "mái vòm", "chiều sâu", "phối cảnh", "lỗ trên tường"]},
  {"id": "BRANCH_2C", "title": "Hai người đứng và hai người quỳ", "short": "Người đứng và người quỳ",
   "keywords": ["người đứng", "người quỳ", "người phụ nữ", "người đàn ông", "áo đỏ", "hai bên"]},
  {"id": "BRANCH_2D", "title": "Bộ xương dưới cùng", "short": "Bộ xương dưới cùng",
   "keywords": ["bộ xương", "ngôi mộ", "hàng chữ", "dưới cùng", "cái chết"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự trang nghiêm và nặng nề của bức tranh"},
                 "BRANCH_3B": {"title": "Một lỗ thủng trên tường", "focus": "người xem đứng trước một không gian giả như thật"},
                 "BRANCH_3C": {"title": "Từ ngôi mộ lên thập giá", "focus": "hành trình đọc tranh từ dưới lên trên"}},
 "facts": [
  {"code": "C1", "topic": "Bức bích họa và người vẽ", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "masaccio", "ở đâu", "nhà thờ"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, ở đâu",
   "content": "Masaccio vẽ bức bích họa này khoảng 1425–1428 trên tường nhà thờ dòng Đa Minh Santa Maria Novella ở Florence. Ông mất cuối năm 1428 khi mới 26 hoặc 27 tuổi, để lại không nhiều tác phẩm. Đây là một trong những bức tranh lớn đầu tiên của thời Phục Hưng dùng phép phối cảnh đường thẳng."},
  {"code": "C2", "topic": "Như một lỗ thủng trên tường", "source": W, "keywords": ["phối cảnh", "trần vòm", "lỗ trên tường", "đánh lừa", "chiều sâu"],
   "trigger_condition": "Hỏi về trần vòm, phối cảnh",
   "content": "Masaccio tuân thủ nghiêm ngặt phép phối cảnh mới được phát minh, với điểm tụ ngang tầm mắt người xem. Vasari tả rằng trần vòm chia ô có hoa hồng thu nhỏ dần đẹp tới mức như có một cái lỗ khoét vào tường. Hiệu ứng ấy gọi là 'trompe-l'œil', tiếng Pháp nghĩa là đánh lừa con mắt."},
  {"code": "C3", "topic": "Kích thước như người thật", "source": W, "keywords": ["kích thước", "bao lớn", "cao bao nhiêu", "người thật"],
   "trigger_condition": "Hỏi bức tranh lớn cỡ nào",
   "content": "Bức bích họa rộng khoảng 317 cm và cao khoảng 667 cm. Các nhân vật gần bằng người thật; với một người trưởng thành đứng trước tranh, tầm mắt nằm hơi trên 'mặt đất' trong tranh: cái chết ở ngay trước mặt, lời hứa cứu rỗi ở phía trên."},
  {"code": "C4", "topic": "Bàn thờ thật giữa tranh", "source": W, "keywords": ["bàn thờ", "gờ", "khoảng trống giữa", "nến"],
   "trigger_condition": "Hỏi về dải trống ngang giữa tranh",
   "content": "Ban đầu, một gờ đá thật được gắn nhô ra ở dải trống giữa hai phần trên và dưới, dùng làm bàn thờ, cao khoảng 1,5 mét so với sàn. Gờ thật này hòa với kiến trúc vẽ, làm ảo giác càng như thật. Phần trên bức tranh vẫn còn dấu khói nến và hơi nóng từ bàn thờ ấy."},
  {"code": "C5", "topic": "Hai người quỳ", "source": W, "certainty": "contested", "keywords": ["người quỳ", "người đặt vẽ", "lenzi", "berti", "ai đặt"],
   "trigger_condition": "Hỏi hai người quỳ là ai",
   "content": "Hai người quỳ hai bên là chân dung người đặt vẽ, gần như chắc chắn là người Florence đương thời, nhưng chưa xác định được là ai. Giả thuyết hàng đầu là gia đình Lenzi hoặc gia đình Berti; năm 2012 người ta tìm thấy giấy tờ cho thấy nhà Berti có một ngôi mộ ở chân bức tranh. Điều mới lạ là họ được vẽ to bằng các nhân vật thánh, chứ không nhỏ hơn như thường lệ."},
  {"code": "C6", "topic": "Hàng chữ trên ngôi mộ", "source": W, "keywords": ["hàng chữ", "dòng chữ", "bộ xương", "nói gì", "ngôi mộ"],
   "trigger_condition": "Hỏi hàng chữ trên bộ xương nói gì",
   "content": "Phía trên bộ xương nằm trên quan tài có một dòng chữ tiếng Ý như được khắc vào tường, nghĩa là: 'Ta đã từng là những gì các ngươi đang là, và những gì ta đang là, các ngươi rồi cũng sẽ là'. Đây là một lời nhắc về cái chết (memento mori), một bài học dành cho người xem."},
  {"code": "C7", "topic": "Các nhân vật thánh", "source": W, "keywords": ["là ai", "ba ngôi", "đức mẹ", "gioan", "chim bồ câu"],
   "trigger_condition": "Hỏi các nhân vật là ai",
   "content": "Tên đầy đủ của tranh là 'Chúa Ba Ngôi, với Đức Mẹ, Thánh Gioan và những người đặt vẽ'. Chúa Cha đứng phía sau đỡ thập giá, chim bồ câu là Chúa Thánh Thần, Chúa Con trên thập giá. Chúa Cha là nhân vật duy nhất không được vẽ chiếm một không gian ba chiều rõ ràng, vì Ngài được coi là không thể đo lường."},
  {"code": "C8", "topic": "Học từ kiến trúc La Mã", "source": W, "certainty": "contested", "keywords": ["kiến trúc", "khải hoàn môn", "la mã", "brunelleschi", "cột"],
   "trigger_condition": "Hỏi về kiến trúc trong tranh",
   "content": "Kiến trúc trong tranh lấy cảm hứng từ khải hoàn môn La Mã cổ, với cột kiểu Ionic và trụ kiểu Corinth. Có giả thuyết kiến trúc sư Brunelleschi đã góp ý, vì các thí nghiệm phối cảnh của ông có lẽ là nguồn cảm hứng; nhưng chưa có bằng chứng cụ thể."},
  {"code": "C9", "topic": "Bị che rồi được tìm lại", "source": W, "keywords": ["bị che", "vasari", "tìm lại", "phục chế", "lịch sử"],
   "trigger_condition": "Hỏi lịch sử bức tranh",
   "content": "Khoảng năm 1570, khi sửa nhà thờ, Giorgio Vasari không phá bức bích họa mà dựng một bàn thờ mới phía trước, vô tình che và bảo vệ nó. Bức tranh được tìm lại năm 1860; phần thập giá phía trên bị chuyển sang vải và dời chỗ. Phần ngôi mộ phía dưới được tìm thấy sau, và hai phần được ghép lại đúng chỗ cũ năm 1952."},
  {"code": "C10", "topic": "Như một chứng minh toán học", "source": W, "keywords": ["ý nghĩa", "ảnh hưởng", "nổi tiếng vì sao", "logic"],
   "trigger_condition": "Hỏi bức tranh có ý nghĩa gì",
   "content": "Bức bích họa có ảnh hưởng sâu rộng tới nhiều thế hệ họa sĩ Florence. Nhà văn Mary McCarthy so sánh nó với một phép chứng minh toán học: Chúa Cha là tiên đề, từ đó mọi thứ khác lần lượt suy ra. Với người tín hữu thế kỷ 15, thông điệp là: ai rồi cũng chết, chỉ đức tin mới giúp vượt qua sự hữu hạn ấy."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Hàng chữ trên bộ xương nói gì?",
                     "Vì sao trần vòm trông sâu như thật?", "Hai người quỳ là ai?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt, từ bộ xương dưới cùng, qua hai người quỳ, lên thập giá và trần vòm. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Như thật, như có chiều sâu", "Bạn cảm được chiều sâu ngay từ cái nhìn đầu: trần vòm phía trên như khoét lõm vào bức tường, kéo mắt đi vào trong.", q("Q1.1_A")),
   ("Trang nghiêm, nặng nề", "Bạn đón nhận sức nặng của bức tranh: thập giá ở giữa, bộ xương ở dưới, và không một gương mặt nào mỉm cười.", q("Q1.1_B")),
   ("Cân đối, chính xác", "Mắt bạn bắt được trật tự: hai bên gần như soi gương nhau, mọi thứ xếp quanh một trục thẳng đứng ở giữa.", q("Q1.1_C")),
   ("Hơi đáng sợ", "Cảm giác rờn rợn ấy có chỗ dựa trong tranh: ngay dưới cùng, sát tầm mắt, là một bộ xương nằm dài trên quan tài.", q("Q1.1_D")),
   ("Thiêng liêng", "Bạn cảm thấy một điều thiêng liêng: mọi thứ hướng lên cao, từ những người quỳ lên tới thập giá và người phía sau.", q("Q1.1_E")),
   ("Cũ, phai màu", "Bạn để ý tới dấu vết thời gian: có những mảng màu nhạt, những chỗ loang lổ trên bức tường cũ.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng tầng của bức tường nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác chiều sâu thường đến từ những đường thẳng. Bạn thấy nó rõ nhất ở đâu?", [
   ("Trần vòm kẻ ô", "Bạn lần theo những ô vuông nhỏ dần trên trần vòm: càng vào sâu chúng càng hẹp lại, như một đường hầm.", b("BRANCH_2B")),
   ("Những cột hai bên", "Bạn thấy các cột đứng ra phía trước còn vòm cung lùi vào trong, chính sự chồng lớp ấy làm bức tường có độ sâu.", b("BRANCH_2E"), CL),
   ("Người quỳ ở phía trước", "Bạn để ý hai người quỳ như ở ngay ngoài mép tranh, gần người xem hơn hẳn những gì phía trong vòm.", b("BRANCH_2C")),
   ("Ngôi mộ phía dưới", "Bạn nhìn xuống ngôi mộ phía dưới: nó nằm trong một hốc lõm, như thể bức tường có thêm một tầng hầm.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem chiều sâu ấy được tạo ra thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Vẻ trang nghiêm thường đến từ những chi tiết cụ thể. Bạn thấy nó rõ nhất ở đâu?", [
   ("Thập giá ở giữa", "Bạn chọn thập giá, thứ nằm ngay chính giữa: mọi đường nét trong tranh đều như dồn về trục dọc ấy.", b("BRANCH_2A")),
   ("Những gương mặt lặng", "Bạn để ý những gương mặt lặng: không ai cười, không ai khóc to, cảm xúc được giữ lại rất kín.", b("BRANCH_2C")),
   ("Bộ xương dưới cùng", "Bạn dừng ở bộ xương: một hình ảnh trần trụi nằm ngay dưới chân mọi nhân vật khác.", b("BRANCH_2D")),
   ("Kiến trúc trang trọng", "Bạn thấy kiến trúc tự nó đã trang trọng: cột đá, vòm cung và trần ô vuông như cổng của một nơi linh thiêng.", b("BRANCH_2B")),
 ], fb="Mình cùng xem sự trang nghiêm ấy được dựng nên thế nào nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự cân đối thường đến từ cách sắp xếp. Bạn thấy điều gì làm bức tranh cân đối nhất?", [
   ("Trục dọc ở giữa", "Bạn nhìn ra trục giữa: người râu trắng, chim bồ câu và thập giá xếp thẳng trên một đường dọc.", b("BRANCH_2A")),
   ("Các nhân vật hai bên", "Bạn thấy các nhân vật hai bên như đối nhau qua tấm gương: hai người đứng trong vòm, hai người quỳ ở ngoài.", b("BRANCH_2C")),
   ("Trần vòm đều đặn", "Bạn để ý trần vòm: những ô vuông xếp đều như lưới, hàng nào cũng nhỏ dần theo cùng một nhịp.", b("BRANCH_2B")),
   ("Khung kiến trúc", "Bạn thấy cả bức tranh được giữ trong một khung hình học: cột, vòm, gờ đá chia không gian rất chặt.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự cân đối ấy được tính toán thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cảm giác đáng sợ thường đến từ một chi tiết. Bạn muốn nhìn kỹ điều gì?", [
   ("Bộ xương", "Bạn muốn nhìn thẳng vào điều làm mình sợ, mình cùng xuống phần dưới cùng, nơi bộ xương nằm, nhé.", b("BRANCH_2D")),
   ("Thập giá", "Bạn chọn nhìn thập giá trước, mình cùng lên trục giữa, nơi có người trên thập giá và người đứng phía sau nhé.", b("BRANCH_2A")),
   ("Bóng tối trong tranh", "Bạn để ý những vùng tối trong tranh, mình cùng xem ánh sáng chạm vào đâu và bỏ lại đâu trong bóng nhé.", b("BRANCH_2E"), CL),
   ("Gương mặt những người đứng", "Bạn thấy những gương mặt nghiêm trang cũng có thể làm mình chột dạ, mình cùng nhìn kỹ họ nhé.", b("BRANCH_2C")),
 ], fb="Cảm giác sợ có thể là bước đầu để hiểu thông điệp của bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự thiêng liêng hiện rõ nhất ở đâu, theo bạn?", [
   ("Nhân vật cao nhất", "Bạn ngước lên nhân vật cao nhất: người râu trắng đứng phía sau, hai tay dang ra như giữ lấy cả thập giá.", b("BRANCH_2A")),
   ("Chim bồ câu", "Bạn tìm thấy chim bồ câu trắng nhỏ xíu giữa hai nhân vật, một chi tiết rất dễ bị bỏ qua.", b("BRANCH_2A")),
   ("Người phụ nữ chỉ tay", "Bạn để ý người phụ nữ nhìn ra phía mình và giơ tay chỉ lên, như đang dẫn đường cho ánh mắt.", b("BRANCH_2C")),
   ("Trần vòm như bầu trời", "Bạn thấy trần vòm như một bầu trời có trật tự, những ô vuông xếp đều như các vì sao.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm xem sự thiêng liêng ấy được vẽ thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Khi thấy những vết cũ và chỗ phai màu, bạn muốn nhìn vào điều gì trước?", [
   ("Những chỗ còn rõ", "Bạn tìm tới những chỗ còn rõ: thân người trên thập giá và các gương mặt vẫn giữ được nhiều nét.", b("BRANCH_2A")),
   ("Phần trần vòm", "Bạn để ý trần vòm: dù màu đã phai, những ô vuông vẫn đủ rõ để tạo cảm giác sâu hút.", b("BRANCH_2B")),
   ("Phần dưới cùng", "Bạn nhìn xuống phần dưới cùng, nơi màu nhạt và loang lổ nhiều nhất, bộ xương gần như chìm vào đá.", b("BRANCH_2D")),
   ("Dấu vết thời gian", "Bạn để ý những mảng màu không khớp nhau, như những miếng vá trên một tấm áo cũ.", b("BRANCH_2E"), CL),
 ], fb="Một bức tranh cũ vẫn kể được rất nhiều nếu mình nhìn đủ chậm.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Trục giữa", "Bạn chọn bắt đầu từ trục giữa, mình cùng nhìn thập giá và người đứng phía sau nhé.", b("BRANCH_2A")),
   ("Phần trên cao", "Bạn ngước lên phần cao nhất, mình cùng nhìn trần vòm với những ô vuông nhỏ dần nhé.", b("BRANCH_2B")),
   ("Những người hai bên", "Bạn chọn những con người hai bên, mình cùng nhìn hai người đứng trong vòm và hai người quỳ ở ngoài nhé.", b("BRANCH_2C")),
   ("Phần dưới cùng", "Bạn muốn bắt đầu từ dưới cùng, mình cùng nhìn bộ xương và ngôi mộ nhé.", b("BRANCH_2D")),
   ("Khung kiến trúc và ánh sáng", "Bạn chọn lùi lại một bước, mình cùng nhìn cả khung kiến trúc và ánh sáng trên bức tường nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn trục ở giữa: nhân vật râu trắng phía sau, chim bồ câu và thập giá nhé. Điều gì giữ mắt bạn lại đầu tiên?", [
   ("Người râu trắng đứng phía sau", "Bạn để ý người râu trắng đứng phía sau: hai tay ông dang rộng, giữ lấy hai đầu thanh ngang của thập giá.", q("Q2A.2_A")),
   ("Chim bồ câu nhỏ", "Bạn tìm thấy chim bồ câu trắng nhỏ, đôi cánh dang ra ngay dưới cằm người râu trắng, phía trên thập giá.", q("Q2A.2_B")),
   ("Người trên thập giá", "Bạn dừng ở người trên thập giá: thân hình được vẽ có xương, có cơ, sáng lên giữa nền tối.", q("Q2A.2_C")),
   ("Ba nhân vật thành một đường", "Bạn nhìn ra cả ba như xếp trên một đường thẳng đứng, từ đầu người râu trắng xuống tới chân thập giá.", q("Q2A.2_B")),
 ], fb="Trục giữa là trái tim của bức bích họa."),
 "Q2A.2_A": Q("Bạn thử nhìn người râu trắng: đứng trên một gờ cao, hai tay dang ra đỡ thập giá, mắt nhìn thẳng. Ông trông như thế nào?", [
   ("Uy nghiêm", "Bạn cảm thấy uy quyền ấy từ vị trí của ông: đứng cao nhất, phía sau tất cả, hai tay ôm trọn thập giá.", None),
   ("Bình thản", "Bạn đọc thấy sự bình thản trên gương mặt ông: không nhíu mày, không cúi đầu, ánh mắt lặng yên.", None),
   ("Nghiêm khắc", "Bạn để ý ánh mắt nhìn thẳng ra phía trước: không né tránh, không mềm đi, như đang nhìn chính người xem.", None),
   ("Che chở", "Bạn đọc thấy sự che chở trong cử chỉ ấy: hai cánh tay mở rộng như vòng ôm phía sau thập giá.", None),
 ], fb="Nhân vật phía sau là đỉnh của trục dọc, nơi mọi thứ bắt đầu.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi các nhân vật là ai", "C7")),
 "Q2A.3_A": Q("Bạn thử để ý chân người râu trắng: theo bạn, ông đang đứng ở đâu trong không gian ấy?", [
   ("Khó xác định", "Bạn thấy đúng cái khó: ông đứng trên một gờ nào đó, nhưng gờ ấy nằm ở đâu trong căn phòng thì không rõ.", None),
   ("Trên một gờ cao phía sau", "Bạn đặt ông ở cuối không gian, trên một bệ cao sát bức tường phía sau, xa hơn thập giá một khoảng.", None),
   ("Như không đứng ở đâu cả", "Bạn cảm thấy ông như lơ lửng: mọi thứ khác đều có chỗ đứng rõ ràng, chỉ riêng ông thì không.", None),
   ("Mình chưa để ý", "Không sao, bạn thử tìm chân ông rồi so với các ô vuông trên trần, xem ông ở gần hay xa mình nhé.", None),
 ], fb="Có lẽ họa sĩ cố ý để nhân vật cao nhất không thuộc hẳn về không gian đo đếm được.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho nhân vật phía sau một từ, bạn chọn từ nào?", [
   ("Vững chãi", "Bạn thấy ông như cột trụ giữ cả bức tranh: đứng thẳng, ngay chính giữa, sau lưng mọi nhân vật khác.", None),
   ("Xa cách", "Bạn cảm được khoảng cách: ông đứng cao, phía sau, ánh mắt không hướng vào ai trong tranh.", None),
   ("Bao dung", "Bạn đọc thấy sự bao dung trong hai cánh tay dang rộng, như đang ôm lấy tất cả những gì phía trước.", None),
   ("Bí ẩn", "Bạn giữ lại sự bí ẩn: một nhân vật không rõ đứng ở đâu, gương mặt lặng, không để lộ điều đang nghĩ.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Chim bồ câu nhỏ nằm ngay giữa người râu trắng và thập giá. Bạn nghĩ nó có vai trò gì?", [
   ("Nối hai nhân vật", "Bạn thấy chim bồ câu như một nhịp nối: nó nằm đúng khoảng trống giữa đầu người phía sau và thập giá.", None),
   ("Một biểu tượng", "Bạn đọc chim bồ câu như một biểu tượng; màu trắng và vị trí ngay chính giữa trục làm nó rất đáng chú ý.", None),
   ("Mình không để ý trước đó", "Không sao, chim bồ câu rất nhỏ; bạn thử nhìn ngay dưới chòm râu trắng, sẽ thấy đôi cánh dang ra.", None),
   ("Như hơi thở giữa hai người", "Bạn tìm được một hình ảnh rất riêng: chim bồ câu như hơi thở đi từ người phía sau xuống người trên thập giá.", None),
 ], fb="Ba hình ảnh xếp theo trục dọc kể một ý niệm khó vẽ nhất của đức tin.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi chim bồ câu là gì", "C7")),
 "Q2A.3_B": Q("Ba nhân vật trên một trục thẳng, mà tên bức tranh là 'Ba Ngôi'. Bạn nghĩ họa sĩ muốn nói gì bằng trục thẳng ấy?", [
   ("Ba mà là một", "Bạn đọc ba hình ảnh trên cùng một đường như một khối: tách riêng ra thì trục ấy sẽ gãy.", None),
   ("Một thứ tự từ trên xuống", "Bạn thấy một thứ tự từ trên xuống: từ người đứng cao nhất, qua chim bồ câu, xuống tới thân người trên thập giá.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ nó lại; khi nhìn thêm các phần khác, có thể bạn sẽ thấy trục ấy rõ hơn.", None),
 ], fb="Một đường thẳng có thể chứa cả một ý niệm thần học.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Bạn thử nhìn thân hình người trên thập giá: cơ bắp, xương sườn, đầu gục xuống. Bạn thấy họa sĩ vẽ thế nào?", [
   ("Rất thật", "Bạn thấy một cơ thể có sức nặng: xương sườn, bắp tay, đầu gối đều được vẽ như của một người thật.", None),
   ("Bình thản", "Bạn để ý thân hình không quằn quại: tư thế thẳng, gương mặt lặng, nỗi đau như được giữ lại bên trong.", None),
   ("Đau buồn", "Bạn cảm thấy nỗi buồn từ cái đầu gục xuống vai, một cử chỉ nhỏ mà làm cả trục giữa nặng trĩu.", None),
 ], fb="Masaccio nổi tiếng vì vẽ con người có sức nặng và khối thật.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Người trên thập giá được vẽ như một người thật, ở giữa một kiến trúc rất thật. Bạn thấy điều đó làm câu chuyện gần hơn hay xa hơn?", [
   ("Gần hơn", "Bạn thấy câu chuyện gần lại: một cơ thể thật trong một căn phòng thật, như xảy ra ngay trước mặt mình.", b("BRANCH_3B")),
   ("Vừa gần vừa xa", "Bạn giữ được cả hai: gần vì mọi thứ đều có hình khối, xa vì đó vẫn là một cảnh được tôn kính.", b("BRANCH_3C")),
   ("Xa hơn", "Bạn cảm thấy dù vẽ thật đến đâu, cảnh ấy vẫn ở phía bên kia bức tường, ngoài tầm với của mình.", b("BRANCH_3A")),
   ("Mình muốn nhìn lại kiến trúc", "Bạn muốn xem cái khung chứa cảnh ấy, mình cùng ngước lên trần vòm kẻ ô nhé.", b("BRANCH_2B")),
 ], fb="Sự chân thật là cách đưa điều thiêng liêng lại gần người xem."),
}

B2B = {
 "Q2B.1": Q("Mình cùng nhìn lên trần vòm kẻ ô phía trên nhé. Điều gì ở trần vòm thu hút bạn đầu tiên?", [
   ("Các ô vuông nhỏ dần", "Bạn để ý những ô vuông thu nhỏ dần, hàng sau hẹp hơn hàng trước, như đang lùi sâu vào trong tường.", q("Q2B.2_A")),
   ("Những bông hoa trong ô", "Bạn nhìn ra những bông hoa nhỏ ở giữa mỗi ô, một chi tiết trang trí rất dễ lướt qua.", q("Q2B.2_B")),
   ("Như một đường hầm", "Bạn cảm thấy trần vòm như một đường hầm: nó cong xuống hai bên rồi chạy sâu vào phía sau.", q("Q2B.2_A")),
   ("Màu đỏ và xanh", "Bạn bắt được nhịp màu xen kẽ trên trần, những mảng đỏ và xanh lặp lại đều đặn qua từng hàng ô.", q("Q2B.2_B")),
 ], fb="Trần vòm là nơi thể hiện rõ nhất phát minh mới của thời Phục Hưng."),
 "Q2B.2_A": Q("Bạn thử dõi theo các đường của trần vòm: chúng thu nhỏ dần về phía sau. Mắt bạn bị kéo vào sâu tới đâu?", [
   ("Rất sâu, như một căn phòng phía sau", "Bạn để mắt đi theo các đường tới tận cùng và thấy như có cả một căn phòng phía sau bức tường.", None),
   ("Tới bức tường phía sau người râu trắng", "Bạn dừng lại ở bức tường phía sau người râu trắng, nơi những đường của trần vòm như khép lại.", None),
   ("Mình không thấy sâu lắm", "Không sao, bạn thử nheo mắt hoặc lùi xa màn hình một chút, rồi nhìn lại hàng ô cuối cùng trên trần nhé.", None),
 ], fb="Đây là một trong những bức tranh lớn đầu tiên dùng phép phối cảnh mới.", d=q("Q2B.5_A"),
    **trig("Người dùng hỏi về phối cảnh, chiều sâu", "C2")),
 "Q2B.5_A": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã phóng to riêng phần trần vòm trên màn hình, không còn nhân vật nào bên dưới. Khi chỉ còn những ô vuông, bạn thấy trần vòm lõm sâu hay phẳng ra?", [
   ("Vẫn lõm sâu như một đường hầm", "Bạn thấy chiều sâu không cần tới các nhân vật: chỉ những ô vuông nhỏ dần là đủ kéo mắt mình vào trong.", None),
   ("Cong như mặt trong một chiếc ống", "Bạn để ý đường cong của vòm: các hàng ô uốn xuống hai bên, như mình đang nhìn vào lòng một ống tròn.", None),
   ("Phẳng hơn khi không có người", "Bạn nhận ra các nhân vật cũng góp phần tạo chiều sâu: thiếu họ đứng phía trước, trần vòm bớt sâu đi.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn hàng ô gần mép vòm rồi tới hàng ô sâu nhất, xem chúng có to nhỏ khác nhau không nhé.", None),
 ], fb="Tách riêng một phần là cách để biết chiều sâu của bức tranh nằm ở đâu.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Bức tranh vẽ trên một bức tường phẳng. Vậy mà người ta nói nó như một cái lỗ khoét vào tường. Bạn thấy điều đó thế nào?", [
   ("Kỳ diệu", "Bạn cảm được điều kỳ diệu: chỉ bằng màu trên một mặt tường phẳng mà mắt mình tin có một căn phòng.", None),
   ("Như ảo thuật", "Bạn gọi đúng cảm giác bị đánh lừa: biết là tường phẳng, mà mắt vẫn cứ thấy một khoảng lõm vào.", None),
   ("Bình thường với mình", "Bạn thấy hiệu ứng ấy quen thuộc, vì mắt mình ngày nay đã gặp rất nhiều hình ảnh có chiều sâu.", None),
   ("Mình muốn đứng xa để thử", "Bạn muốn tự thử, ý hay đấy: lùi xa một chút rồi nhìn lại trần vòm, xem khoảng lõm có rõ hơn không nhé.", None),
 ], fb="Thời ấy, tạo được chiều sâu thật trên tường là một bước ngoặt lớn.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu trần vòm được vẽ phẳng, các ô vuông bằng nhau, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất chiều sâu", "Bạn hình dung các nhân vật mất chỗ đứng: không còn không gian sau lưng, họ như bị dán phẳng lên tường.", None),
   ("Giống tranh thời trước", "Bạn tưởng tượng một bức tranh phẳng hơn, nơi các nhân vật xếp cạnh nhau như trên một tấm bảng.", None),
   ("Không khác mấy", "Bạn thấy sức nặng nằm ở các nhân vật: thập giá, người quỳ, bộ xương vẫn đủ kể câu chuyện của mình.", None),
 ], fb="Thử đổi một yếu tố là cách thấy nó quan trọng thế nào.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử nhìn kỹ các ô vuông: mỗi ô có một bông hoa nhỏ ở giữa, màu xen kẽ. Bạn thấy chi tiết ấy thế nào?", [
   ("Tỉ mỉ", "Bạn để ý sự tỉ mỉ: bông hoa ở ô xa cũng thu nhỏ theo đúng ô của nó, không bông nào bị quên.", None),
   ("Sang trọng", "Bạn thấy sự sang trọng: trần ô vuông có hoa như trần của một công trình lớn bằng đá.", None),
   ("Mình không nhìn rõ", "Các ô khá nhỏ và màu đã phai, bạn thử phóng to vùng trần vòm để tìm bông hoa ở giữa mỗi ô nhé.", None),
 ], fb="Những bông hoa thu nhỏ dần là cách chứng minh phối cảnh đúng.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Trần vòm, cột trụ và vòm cung giống kiến trúc La Mã cổ. Bạn nghĩ vì sao họa sĩ chọn kiểu kiến trúc ấy?", [
   ("Để tôn vinh quá khứ huy hoàng", "Bạn đoán người vẽ muốn gợi lại một quá khứ huy hoàng; những cột đá và vòm cung quả thật mang dáng cổ kính.", None),
   ("Để tạo sự vững chãi", "Bạn thấy kiến trúc đá vuông vức gợi sự vững chãi, như một nền móng chắc cho cảnh thiêng phía trong.", None),
   ("Mình không chắc", "Không chắc cũng không sao, ở phần sau mình có thể cùng tìm hiểu kiểu kiến trúc này đến từ đâu.", None),
 ], fb="Kiến trúc trong tranh là lời tuyên bố về một thời đại mới nhìn về quá khứ.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết về kiến trúc", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn bốn người hai bên nhé: hai người đứng trong vòm, hai người quỳ ngoài vòm. Điều gì thu hút bạn đầu tiên?", [
   ("Người phụ nữ chỉ tay", "Bạn để ý người phụ nữ bên trái: bà không nhìn thập giá mà nhìn ra ngoài, một tay giơ lên chỉ.", q("Q2C.2_A")),
   ("Người đàn ông nhìn lên", "Bạn dõi theo người đàn ông trẻ bên phải: đầu ngửa lên, ánh mắt hướng về thân người trên thập giá.", q("Q2C.2_B")),
   ("Hai người quỳ", "Bạn chú ý hai người quỳ ở ngoài cùng, chắp tay, đứng ngoài khung vòm, gần phía người xem.", q("Q2C.2_C")),
   ("Áo đỏ của người quỳ", "Mắt bạn bắt được mảng đỏ: người quỳ bên trái mặc áo đỏ, một màu rất nổi trên nền đá xám.", q("Q2C.2_C")),
 ], fb="Bốn người hai bên là những người đứng giữa người xem và điều thiêng liêng."),
 "Q2C.2_A": Q("Bạn thử nhìn người phụ nữ bên trái: không nhìn thập giá mà nhìn ra phía bạn, tay chỉ lên. Bạn cảm thấy thế nào?", [
   ("Như được mời nhìn lên", "Bạn cảm thấy được mời: ánh mắt bà hướng ra phía mình, còn bàn tay chỉ lên, như nói “hãy nhìn kìa”.", None),
   ("Như bị nhắc nhở", "Bạn cảm thấy như bị nhắc nhở: ánh nhìn của bà nghiêm, không mỉm cười, như đang chờ mình hiểu ra điều gì.", None),
   ("Buồn", "Bạn đọc thấy nỗi buồn trên gương mặt bà, lặng lẽ, không khóc, như đã chấp nhận điều đang diễn ra.", None),
 ], fb="Người phụ nữ là cầu nối giữa người xem và trục thiêng liêng.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Mình đã phóng to gương mặt và bàn tay người phụ nữ trên màn hình rồi đó. Nhìn gần, bạn thấy ánh mắt hay bàn tay của bà nói nhiều hơn?", [
   ("Ánh mắt", "Bạn dừng ở ánh mắt: bà nhìn thẳng ra ngoài, không chớp, như đang tìm đúng người đứng trước bức tường.", None),
   ("Bàn tay", "Bạn để ý bàn tay mở ra, lòng bàn tay hướng lên, như đang trình bày điều gì cho người xem thấy.", None),
   ("Cả hai đi cùng nhau", "Bạn thấy ánh mắt gọi mình lại, còn bàn tay chỉ đường: hai cử chỉ ấy làm thành một lời mời trọn vẹn.", None),
   ("Gương mặt buồn hơn mình nghĩ", "Nhìn gần, bạn thấy những nếp nhăn và đôi mắt trũng, một nỗi buồn mà nhìn từ xa dễ bỏ qua.", None),
 ], fb="Ánh mắt và cử chỉ của một nhân vật có thể dẫn đường cho người xem.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người phụ nữ nhìn ra, người đàn ông nhìn lên. Bạn thấy hai cách nhìn ấy kể điều gì?", [
   ("Một người hướng dẫn, một người chiêm ngưỡng", "Bạn thấy hai vai trò: một người quay ra dẫn đường cho mình, một người lặng ngước nhìn thập giá.", None),
   ("Một người nói với con người, một người nói với Chúa", "Bạn đọc ra hai hướng: một ánh nhìn quay về con người, một ánh nhìn hướng lên điều thiêng liêng.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ lại; bạn thử nhìn lại hướng mắt của từng người khi đi tiếp nhé.", None),
 ], fb="Hướng nhìn của mỗi nhân vật là một phần của câu chuyện.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Người đàn ông trẻ ngước nhìn lên thập giá, hai tay chắp. Bạn đọc thấy gì ở người ấy?", [
   ("Thành kính", "Bạn đọc thấy sự thành kính: đầu ngửa lên, hai tay chắp, cả người như hướng về một điểm duy nhất.", None),
   ("Đau buồn", "Bạn cảm thấy nỗi đau của người đứng nhìn người mình thương chịu khổ, mà không làm gì được.", None),
   ("Bình thản", "Bạn để ý gương mặt lặng, không xao động, như một người đã ở lại rất lâu dưới chân thập giá.", None),
 ], fb="Ánh nhìn lên của người đàn ông dẫn mắt người xem lên trên.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi hai người đứng là ai", "C7")),
 "Q2C.3_B": Q("Người đàn ông trẻ mặc áo đỏ, người phụ nữ bên kia mặc áo sẫm gần như hòa vào bóng tối. Bạn thấy hai màu áo ấy làm hai người khác nhau thế nào?", [
   ("Áo đỏ làm anh nổi bật hơn", "Bạn để ý mảng đỏ: nó kéo mắt về phía người đàn ông trẻ, rồi theo ánh nhìn của anh lên thập giá.", None),
   ("Áo sẫm làm bà trầm và buồn hơn", "Bạn cảm thấy màu áo sẫm phủ lên người phụ nữ một vẻ tang tóc, như bà đã chuẩn bị cho nỗi mất mát.", None),
   ("Hai màu như hai cảm xúc", "Bạn đọc hai màu như hai cách đứng trước nỗi đau: một người còn rực lên, một người đã lặng xuống.", None),
   ("Mình không để ý màu áo", "Không sao, bạn thử nhìn hai người đứng hai bên thập giá, xem bên nào mắt mình dừng lại trước nhé.", None),
 ], fb="Màu áo có thể làm hai nhân vật đứng cạnh nhau mang hai tâm trạng khác nhau.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Mình đã phóng to cả hàng bốn người trên màn hình rồi đó. Bạn thử so hai người quỳ ở ngoài với hai người đứng trong vòm: họ to gần bằng nhau. Bạn thấy điều đó thế nào?", [
   ("Lạ, vì người thường thường được vẽ nhỏ hơn", "Bạn thấy điều lạ: người quỳ, có lẽ là người thường, lại được vẽ to bằng những nhân vật trong vòm.", None),
   ("Tự nhiên", "Bạn thấy điều đó tự nhiên, vì ai cũng là người như nhau; trong tranh, đầu họ gần như ngang tầm với nhau.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so chiều cao đầu của người quỳ với người đứng trong vòm, sẽ thấy khá bất ngờ.", None),
 ], fb="Vẽ người đặt vẽ to bằng các thánh là một điều mới mẻ của bức tranh này.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi hai người quỳ là ai", "C5")),
 "Q2C.3_C": Q("Hai người quỳ ở ngoài khung vòm, gần người xem hơn. Bạn nghĩ vị trí ấy nói gì về họ?", [
   ("Họ là người như mình", "Bạn thấy họ đứng cùng phía với mình: ngoài khung vòm, trên cùng một mặt đất với người xem.", None),
   ("Họ là cầu nối", "Bạn đọc họ như một chiếc cầu: ở giữa người đứng trước tranh và những nhân vật trong vòm.", None),
   ("Họ được ưu ái", "Bạn cảm thấy họ được ưu ái: gần điều thiêng liêng hơn ai hết, mà vẫn ở ngay sát người xem.", None),
 ], fb="Vị trí của người đặt vẽ vừa khiêm nhường vừa có chút đặc quyền.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn xuống phần dưới cùng, nơi có một bộ xương nằm trên quan tài nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hình người nằm trên quan tài", "Bạn nhìn thẳng vào bộ xương nằm dài trên quan tài đá, hai tay xuôi, như một người đang ngủ.", q("Q2D.2_A")),
   ("Hàng chữ phía trên", "Bạn để ý hàng chữ phía trên bộ xương, những nét chữ như được đục vào tường đá.", q("Q2D.2_B")),
   ("Hốc tường tối", "Bạn chú ý hốc tường tối: bộ xương nằm trong một khoảng lõm sâu, tách biệt với phần sáng phía trên.", q("Q2D.2_C")),
   ("Khoảng trống giữa hai phần", "Bạn tìm ra dải trống ngang giữa ngôi mộ và phần trên, một khoảng mà mắt thường lướt qua.", q("Q2D.2_C")),
 ], fb="Phần dưới cùng là lời nhắc nghiêm khắc nhất của bức tranh."),
 "Q2D.2_A": Q("Bạn thử nhìn bộ xương: nằm thẳng, trơ trụi. Bạn cảm thấy thế nào khi nhìn nó?", [
   ("Sợ hãi", "Cảm giác rùng mình ấy rất thật: bộ xương nằm trơ trụi, ngay tầm mắt, không có gì che chắn.", None),
   ("Suy ngẫm", "Bạn để bộ xương dẫn mình vào suy nghĩ: một hình hài ai rồi cũng có, nằm ngay dưới mọi nhân vật.", None),
   ("Bình thản", "Bạn nhìn bộ xương bình thản, như một sự thật tự nhiên của đời người hơn là một điều đáng sợ.", None),
   ("Tò mò", "Bạn tò mò vì sao một bộ xương lại nằm trong bức tranh có thập giá; câu hỏi ấy đáng giữ lại khi đi tiếp.", None),
 ], fb="Bộ xương trong tranh tôn giáo là lời nhắc về cái chết, gọi là memento mori.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã phóng to riêng bộ xương và hàng chữ trên màn hình, che hết thập giá và các nhân vật phía trên. Khi chỉ còn bộ xương, cảm giác của bạn thay đổi thế nào?", [
   ("Nặng nề hơn hẳn", "Bạn thấy khi không còn gì phía trên, bộ xương chỉ còn lại một mình với cái chết, không lối thoát nào.", None),
   ("Lạnh và trống trải", "Bạn để ý chỉ còn màu đá xám và tối: không có một mảng màu ấm nào để mắt nghỉ lại.", None),
   ("Bớt đáng sợ, chỉ như một bia mộ", "Bạn nhìn nó như một ngôi mộ bình thường: một hình người nằm và một hàng chữ khắc phía trên.", None),
   ("Mình muốn biết phía trên là gì", "Bạn thấy bộ xương như còn thiếu một nửa câu chuyện, và mắt mình muốn ngước lên tìm phần còn lại.", None),
 ], fb="Che phần trên đi giúp mình thấy phần dưới đang mang sức nặng nào.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Mình đã mở lại toàn bộ bức tường cho bạn rồi đó. Bộ xương nằm ngay tầm mắt người xem, còn thập giá ở trên cao. Bạn nghĩ vì sao họa sĩ đặt chúng như vậy?", [
   ("Cái chết ở gần, cứu rỗi ở trên", "Bạn đọc ra một hướng: cái chết ở ngay trước mặt, còn điều cứu giúp nằm ở trên cao, phải ngước lên mới thấy.", None),
   ("Để người xem đối mặt với cái chết trước", "Bạn thấy cách sắp xếp buộc mình đối mặt với cái chết trước, rồi mới tới thập giá phía trên.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ lại; bạn thử đặt mắt ở bộ xương rồi ngước dần lên xem cảm giác thế nào.", None),
 ], fb="Thứ tự từ dưới lên trên là một hành trình mà bức tranh muốn người xem đi qua.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về kích thước, tầm mắt", "C3")),
 "Q2D.2_B": Q("Hàng chữ phía trên bộ xương là một câu tiếng Ý cổ. Bạn đoán nó nói gì?", [
   ("Một lời nhắc về cái chết", "Bạn đoán đó là một lời nhắc dành cho người còn sống, vì hàng chữ nằm ngay trên bộ xương.", None),
   ("Tên của người nằm đó", "Bạn đọc hàng chữ như bia mộ: một dòng ghi lại người đã nằm đó, khắc trên đá.", None),
   ("Một lời cầu nguyện", "Bạn đoán đó là lời cầu nguyện, xin bình an cho người đã mất nằm bên dưới.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình sẽ cùng tìm hiểu hàng chữ ấy nói gì ở phần sau.", None),
 ], fb="Hàng chữ là lời bộ xương 'nói' với người xem.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi hàng chữ nói gì", "C6")),
 "Q2D.3_B": Q("Nếu bộ xương có thể nói với bạn một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Tôi từng như bạn", "Bạn để bộ xương nói một câu rất thẳng: nó từng là người như mình, đứng nơi mình đang đứng.", None),
   ("Hãy sống tốt", "Bạn nghe ở bộ xương một lời khuyên: biết rồi ai cũng thế, thì hãy sống cho tử tế.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, hàng chữ thật trên ngôi mộ có thể sẽ trả lời giúp bạn ở phần sau.", None),
 ], fb="Đặt lời cho bộ xương là cách nghe bài học của bức tranh.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết hàng chữ thật nói gì", b("BRANCH_3D"))),
 "Q2D.2_C": Q("Bộ xương nằm trong một hốc tối, như dưới sàn nhà thờ. Bạn thấy họa sĩ vẽ hốc ấy thế nào?", [
   ("Như một hầm mộ thật", "Bạn thấy hốc ấy như một hầm mộ thật, như nhìn xuống qua một lỗ mở trên sàn nhà thờ.", None),
   ("Như một cái giường đá", "Bạn nhìn quan tài như một chiếc giường đá, lạnh và cứng, bộ xương nằm duỗi thẳng trên đó.", None),
   ("Như một tấm gương", "Bạn nhìn ra một ý rất riêng: hầm mộ như tấm gương, phản chiếu chính người đang đứng xem trước nó.", None),
   ("Tối và lạnh", "Bạn cảm thấy bóng tối của hốc ấy cắt phần dưới ra khỏi phần trên sáng sủa đầy màu sắc.", None),
   ("Mình không nhìn rõ", "Phần này bị mất màu khá nhiều, bạn thử phóng to vùng dưới cùng để thấy rõ hình bộ xương nhé.", None),
 ], fb="Hốc tối phía dưới được vẽ như nhìn từ trên xuống, khác hẳn trần vòm nhìn từ dưới lên.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Giữa ngôi mộ và phần trên có một dải trống ngang. Bạn đoán dải ấy từng dùng để làm gì?", [
   ("Một bàn thờ", "Bạn đoán đó từng là một bàn thờ, vì dải trống nằm ngang đúng tầm của một mặt bàn trước bức tường.", None),
   ("Một khoảng ngăn cách", "Bạn đọc dải trống như ranh giới: bên dưới là cái chết, bên trên là cảnh thiêng liêng đầy màu sắc.", None),
   ("Chỉ là phần bị hỏng", "Bạn nghĩ có thể phần ấy đã mất theo thời gian; nhiều chỗ khác trên bức tường cũng đã phai và vỡ.", None),
 ], fb="Dải trống ấy từng là nơi thật và giả gặp nhau.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về dải trống giữa", "C4")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn khung kiến trúc bao quanh mọi nhân vật nhé. Bạn thấy khung ấy giống gì?", [
   ("Một cổng vòm lớn", "Bạn thấy khung kiến trúc như một cổng vòm lớn: hai cột, một vòm cung, mở vào một không gian bên trong.", None),
   ("Một nhà nguyện nhỏ", "Bạn đọc khung ấy như một nhà nguyện nhỏ khoét vào tường, đủ chỗ cho các nhân vật đứng bên trong.", None),
   ("Một sân khấu", "Bạn thấy một sân khấu: các nhân vật như đứng trên bục đá, có trần, có cột, có hậu trường phía sau.", None),
   ("Một khung bao quanh cảnh thánh", "Bạn nhìn ra vai trò của khung: nó ôm lấy cảnh ở giữa và tách cảnh ấy khỏi phần tường xung quanh.", None),
 ], fb="Khung kiến trúc biến một bức tường phẳng thành một không gian.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về kiến trúc", "C8")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Đỏ và xanh xen kẽ", "Bạn thấy đỏ và xanh xuất hiện ở cả áo các nhân vật lẫn trần vòm, như một nhịp màu nối các phần lại.", None),
   ("Màu da của người trên thập giá", "Bạn để ý mảng sáng dọc ở giữa: thân người trên thập giá là vùng sáng nhất trên cả bức tường.", None),
   ("Màu đá xám", "Bạn thấy màu đá xám làm nền: nó lặng lẽ để các mảng áo đỏ và xanh nổi lên.", None),
   ("Mọi màu đều đã nhạt", "Bạn để ý màu đã nhạt nhiều, nhưng khi nheo mắt, các mảng lớn vẫn hiện ra đủ để nhận ra bố cục.", None),
 ], fb="Màu sắc lặp lại giúp mắt đi lại giữa các tầng của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi ánh sáng chiếu vào trong bức tranh. Theo bạn, ánh sáng từ đâu tới?", [
   ("Từ bên trái", "Bạn nhìn ra hướng sáng từ bên trái: các nhân vật sáng ở một bên và chìm dần vào bóng ở bên kia.", q("Q2E.3_A")),
   ("Từ phía trước", "Bạn cảm thấy ánh sáng như đến từ chỗ người xem đứng, chiếu thẳng vào những gì nằm phía trong vòm.", q("Q2E.3_A")),
   ("Từ trên cao", "Bạn thấy ánh sáng như rơi xuống từ trần vòm, phủ lên đầu các nhân vật trước khi tới mặt đất.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nhìn hai bên các cột đá, xem bên nào sáng hơn nhé.", q("Q2E.3_C")),
 ], fb="Tìm nguồn sáng giúp hiểu không gian được dựng thế nào.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu từ một phía làm các thân người có sáng có tối. Điều đó làm họ trông thế nào?", [
   ("Có khối, như tượng", "Bạn thấy sáng tối làm các thân người nổi khối, như những bức tượng đặt trong hốc tường.", None),
   ("Như đang ở trong nhà thờ thật", "Bạn cảm thấy ánh sáng trong tranh như ánh sáng của chính căn phòng nơi bức tường đứng, rất liền mạch.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so hai bên một gương mặt bất kỳ, xem bên nào sáng, bên nào chìm vào bóng nhé.", None),
 ], fb="Ánh sáng có hướng là cách Masaccio làm con người trong tranh có sức nặng thật.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Nếu ánh sáng rơi từ trên cao, bạn thấy nó gợi điều gì?", [
   ("Ánh sáng thiêng liêng", "Bạn đọc ánh sáng từ trên cao như một ánh sáng thiêng, rơi xuống những người đứng bên dưới.", None),
   ("Ánh sáng tự nhiên", "Bạn hình dung ánh sáng tự nhiên rọi qua một ô cửa cao, chiếu xuống như trong một căn phòng lớn.", None),
   ("Mình chưa chắc", "Không chắc cũng không sao, bạn thử nhìn đỉnh đầu các nhân vật, xem chỗ nào sáng nhất nhé.", None),
 ], fb="Ánh sáng có thể vừa thật vừa mang ý nghĩa tượng trưng.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn các cột hai bên và mép vòm: có chỗ màu khác hẳn chỗ khác. Bạn nghĩ vì sao?", [
   ("Vì được vẽ lại sau", "Bạn đoán đó là chỗ được vẽ lại sau; những mảng màu không khớp nhau quả thật giống dấu vết sửa chữa.", None),
   ("Vì ánh sáng chiếu khác", "Bạn đọc sự khác màu như hiệu ứng ánh sáng, chỗ sáng, chỗ tối trên cùng một bề mặt đá.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn kỹ mép ngoài cùng của khung kiến trúc, nơi màu thay đổi rõ nhất nhé.", None),
 ], fb="Một bức bích họa cũ mang theo cả lịch sử những lần được cứu và sửa.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về lịch sử, phục chế", "C9")),
 "Q2E.4": Q("Trần vòm được nhìn từ dưới lên, còn ngôi mộ được nhìn từ trên xuống. Bạn thấy điều ấy làm gì cho người xem?", [
   ("Đặt người xem ở giữa", "Bạn thấy mình được đặt ở giữa: trên đầu là trần vòm, dưới chân là ngôi mộ, như đứng giữa trời và đất.", None),
   ("Tạo cảm giác như thật", "Bạn cảm thấy hai góc nhìn ấy khớp với chỗ mình đứng, nên mọi thứ trông như một căn phòng thật.", None),
   ("Mình chưa thấy sự khác nhau", "Không sao, bạn thử nhìn lại: ở trần vòm mình thấy mặt dưới, còn ở ngôi mộ mình thấy mặt trên.", None),
 ], fb="Hai góc nhìn ngược nhau đặt người xem đúng vào điểm giữa của bức tranh.", d=b("BRANCH_3B")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Thập giá ở trên, bộ xương ở dưới. Bạn thấy hai hình ảnh ấy đang nói chuyện với nhau điều gì?",
   "Nếu bức tranh không có bộ xương phía dưới, bạn nghĩ thông điệp có còn mạnh như vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Trục thiêng liêng đứng ngay dưới trần vòm sâu hun hút. Bạn thấy kiến trúc làm gì cho các nhân vật thánh?",
   "Nếu các nhân vật đứng trước một bức tường phẳng, bạn nghĩ họ có còn uy nghiêm như vậy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Hai người quỳ ở ngoài khung vòm, gần mình hơn. Bạn thấy kiến trúc chia ai ở trong, ai ở ngoài thế nào?",
   "Nếu hai người quỳ được đặt bên trong vòm, bạn nghĩ người xem có còn thấy gần họ không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Hai người quỳ ở ngay phía trên ngôi mộ. Bạn nghĩ họ đang cầu nguyện cho ai?",
   "Nếu hai người quỳ nhìn xuống bộ xương thay vì nhìn lên, bạn nghĩ bức tranh sẽ buồn hơn hay khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Người phụ nữ nhìn ra và chỉ lên thập giá. Bạn thấy bà đang nối bạn với trục giữa thế nào?",
   "Nếu người phụ nữ cũng nhìn lên thập giá như người đàn ông, bạn nghĩ mình có còn được mời vào không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Ngôi mộ nhìn từ trên xuống, trần vòm nhìn từ dưới lên. Bạn thấy mình đang đứng ở đâu giữa hai điều ấy?",
   "Nếu cả bức tranh được nhìn từ một góc duy nhất, bạn nghĩ cảm giác đứng giữa trời và đất có còn không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chính của bức tranh là gì?", [
   ("Trang nghiêm", "Bạn gọi tên sự trang nghiêm, và nó có mặt khắp nơi: trong trục giữa, trong kiến trúc, trong từng gương mặt lặng.", q("Q3A.2_A")),
   ("Suy ngẫm", "Bạn thấy bức tranh khiến mình phải nghĩ, và bộ xương cùng hàng chữ phía dưới là chỗ khởi đầu của suy nghĩ ấy.", q("Q3A.2_B")),
   ("Đau buồn", "Bạn cảm được nỗi đau buồn: đầu gục trên thập giá, gương mặt người phụ nữ, ánh mắt ngước lên của người đàn ông.", q("Q3A.2_C")),
   ("Hy vọng", "Bạn đọc ra hy vọng trong hướng đi của bức tranh: từ cái chết ở dưới đi lên phía trên đầy màu sắc.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn giữ nhiều cảm xúc cùng lúc, và bức tranh có nhiều tầng: mỗi tầng có thể gợi một điều khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi được tên cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự trang nghiêm hiện rõ nhất ở đâu?", [
   ("Ở trục giữa", "Bạn thấy trang nghiêm ở trục giữa: ba hình ảnh xếp thẳng hàng như một nghi lễ không ai dám phá.", None),
   ("Ở kiến trúc", "Bạn đặt sự trang nghiêm vào kiến trúc: cột đá, vòm cung, trần ô vuông như cổng của một thánh đường.", None),
   ("Ở những gương mặt lặng", "Bạn thấy nó trong những gương mặt lặng: không ai bộc lộ mạnh, mọi cảm xúc đều được giữ lại.", None),
 ], fb="Sự trang nghiêm có thể đến từ con người hay từ không gian.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự suy ngẫm hướng về điều gì, theo bạn?", [
   ("Về cái chết", "Bạn hướng suy ngẫm về cái chết: bộ xương nằm đó như một điều ai cũng sẽ gặp.", None),
   ("Về cách sống", "Bạn nghĩ về cách sống: biết rằng mình sẽ như bộ xương kia, thì mỗi ngày nên sống thế nào.", None),
   ("Về đức tin", "Bạn nghĩ về đức tin: điều gì có thể giúp con người nhìn vào cái chết mà không sợ hãi.", None),
 ], fb="Bức tranh được vẽ để người xem dừng lại và suy ngẫm.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự suy ngẫm ấy rõ hơn. Đó là chi tiết nào?", [
   ("Hàng chữ trên ngôi mộ", "Bạn chọn hàng chữ trên ngôi mộ, lời nhắn duy nhất trong tranh nói thẳng với người đang đứng xem.", q("Q3A.4")),
   ("Ánh mắt người phụ nữ", "Bạn chọn ánh mắt người phụ nữ, người duy nhất quay ra phía mình như đang hỏi một câu.", q("Q3A.4")),
   ("Hành trình từ dưới lên", "Bạn thấy cả bức tranh là một con đường từ dưới lên; mình cùng nghĩ thêm về con đường ấy nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Nỗi đau buồn hiện rõ nhất ở ai?", [
   ("Người trên thập giá", "Bạn thấy nỗi buồn rõ nhất ở người trên thập giá: đầu gục xuống, cả thân người trĩu nặng.", None),
   ("Người phụ nữ", "Bạn thấy nỗi buồn ở người phụ nữ: gương mặt lặng, không khóc, như đã chịu đựng rất lâu.", None),
   ("Người đàn ông trẻ", "Bạn thấy nỗi buồn ở người đàn ông trẻ, trong ánh mắt ngước lên như không rời được thập giá.", None),
 ], fb="Nỗi buồn trong tranh được diễn tả rất kìm nén.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Nếu có hy vọng, bạn thấy nó nằm ở đâu?", [
   ("Ở phía trên cao", "Bạn đặt hy vọng ở phía trên cao, nơi trục thiêng liêng đứng sáng, như một lời hứa.", None),
   ("Ở những người quỳ cầu nguyện", "Bạn thấy hy vọng ở hai người quỳ: họ chắp tay cầu xin, tức là họ vẫn còn tin vào điều tốt.", None),
   ("Ở ánh sáng", "Bạn tìm hy vọng trong ánh sáng, thứ chạm vào các nhân vật và làm họ hiện ra giữa nền đá.", None),
 ], fb="Hy vọng trong bức tranh này luôn đi kèm với lời nhắc về cái chết.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ dưới lên trên, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ sợ hãi tới hy vọng", "Bạn đi một hành trình từ nỗi sợ ở bộ xương lên tới niềm hy vọng ở thập giá phía trên.", None),
   ("Từ con người tới thiêng liêng", "Bạn thấy bức tranh đi từ con người lên điều thiêng liêng: từ người quỳ, qua người đứng, tới trục giữa.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ bộ xương lên tới đỉnh vòm một lần nữa, dừng ở mỗi tầng một chút nhé.", None),
 ], fb="Đọc cảm xúc theo chiều dọc là đọc bức tranh như một bậc thang.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại trục giữa", "Bạn muốn quay lại trục giữa, mình cùng nhìn lại thập giá và người đứng phía sau nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh có nhiều tầng như vậy.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Một lỗ thủng trên tường", "Mình cùng nghĩ về ảo giác không gian nhé.", b("BRANCH_3B")),
   ("Từ ngôi mộ lên thập giá", "Mình cùng đọc tranh từ dưới lên nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một bài học. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một bài học về cái chết", "Bạn thấy bức tranh giữ lại một bài học về cái chết, và bộ xương ngay tầm mắt là lời nhắc rõ nhất.", None),
   ("Một niềm tin", "Bạn thấy bức tranh giữ lại một niềm tin, thứ được đặt ở trên cao, cao hơn cả ngôi mộ.", None),
   ("Một phát minh nghệ thuật", "Bạn thấy bức tranh giữ lại một phát minh: cách biến một bức tường phẳng thành một không gian có chiều sâu.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì bộ xương và thập giá là những hình ảnh rất dễ nhận ra.", None),
   ("Có lẽ khác", "Bạn nghĩ mỗi người sẽ thấy khác, tùy họ mang theo niềm tin nào khi đứng trước bức tường này.", None),
   ("Họa sĩ sẽ thấy phối cảnh trước", "Bạn để ý mỗi người nhìn theo mối quan tâm riêng, một người vẽ có thể bị trần vòm hút mắt trước tiên.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh được vẽ để người đứng trong nhà thờ tưởng như có một nhà nguyện thật khoét vào tường. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người bị đánh lừa", "Bạn thấy mình là người bị đánh lừa: biết là tường phẳng, mà vẫn tin có một không gian phía sau.", q("Q3B.2_A")),
   ("Người đứng ngay trước nhà nguyện", "Bạn cảm thấy mình đứng ngay trước nhà nguyện, như chỉ cần bước qua hai người quỳ là vào được.", q("Q3B.2_B")),
   ("Người đứng trước ngôi mộ", "Bạn cảm thấy mình đứng trước ngôi mộ, bộ xương nằm ngay ngang tầm mắt mình.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Bức tranh này được tính toán để đặt người xem vào một vị trí rất cụ thể."),
 "Q3B.2_A": Q("Bạn có thích những tác phẩm đánh lừa con mắt không?", [
   ("Có, rất thú vị", "Bạn thích cái thú bị đánh lừa rồi nhận ra, như khi nhìn trần vòm rồi chợt nhớ đó chỉ là bức tường.", None),
   ("Không, mình thích sự thật", "Bạn thích nghệ thuật thành thật hơn, một cách nhìn khiến ảo giác trong tranh trở thành điều đáng hỏi.", None),
   ("Tùy mục đích", "Bạn cân nhắc mục đích: đánh lừa mắt để giúp người ta cảm thấy gần hơn thì đáng giá hơn để khoe tài.", None),
 ], fb="Ảo giác ở đây không chỉ để chơi, mà để đưa người xem vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn bước lên được vào nhà nguyện ấy, bạn nghĩ mình sẽ đứng ở đâu?", [
   ("Cạnh hai người quỳ", "Bạn muốn đứng cạnh hai người quỳ, cùng một phía với họ, cùng ngước nhìn lên thập giá.", None),
   ("Dưới trần vòm", "Bạn muốn đứng dưới trần vòm, ngửa đầu nhìn những ô vuông nhỏ dần vào bóng tối phía sau.", None),
   ("Mình không dám bước vào", "Bạn thấy e ngại khi bước vào một không gian thiêng như vậy, một cảm giác nhiều người cũng có.", None),
 ], fb="Tưởng tượng bước vào tranh là cách hiểu không gian được dựng cho ai.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bộ xương ở ngay tầm mắt, như đang nhìn bạn. Bạn cảm thấy thế nào?", [
   ("Bị nhắc nhở", "Bạn cảm thấy bị nhắc nhở, như bộ xương đang nói một câu dành riêng cho người đứng trước nó.", None),
   ("Muốn ngước lên", "Bạn muốn ngước lên, rời mắt khỏi cái chết để tìm một điều khác ở phía trên.", None),
   ("Bình thản", "Bạn đứng trước bộ xương bình thản, như trước một sự thật mà ai cũng biết.", None),
 ], fb="Đặt cái chết ngang tầm mắt là cách không để người xem né tránh.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về tầm mắt", "C3")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người phụ nữ chỉ tay có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn lên", "Bạn nghe ở bà một lời mời: hãy nhìn lên, theo đúng hướng bàn tay bà đang chỉ.", None),
   ("Hãy nhớ điều này", "Bạn nghe ở bà một lời nhắc: hãy nhớ điều đang diễn ra ở đây, đừng chỉ đi ngang qua.", None),
   ("Mình không đoán được", "Một gương mặt nghiêm như vậy quả thật khó đoán lời, và có lẽ bà cố ý để lời ấy cho người xem tự nghĩ.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh được treo trong bảo tàng, ở một bức tường trắng, không còn bàn thờ và nhà thờ quanh nó. Trải nghiệm sẽ thay đổi thế nào?", [
   ("Mất đi ảo giác", "Bạn nghĩ ảo giác sẽ yếu đi: không còn nhà thờ xung quanh, khoảng lõm trên tường bớt thuyết phục.", None),
   ("Dễ ngắm hơn", "Bạn thấy điều được: trên tường trắng, có thể đứng gần nhìn kỹ từng chi tiết mà không bị phân tâm.", None),
   ("Mất đi ý nghĩa", "Bạn thấy bức tranh sẽ mất đi một phần ý nghĩa, vì nó được làm cho nơi người ta đến cầu nguyện.", None),
 ], fb="Tưởng tượng một nơi khác giúp thấy nơi gốc quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Nếu đọc bức tranh từ dưới lên: bộ xương, người quỳ, người đứng, thập giá, Chúa Cha. Bạn thấy đó là một hành trình gì?", [
   ("Từ cái chết tới sự sống", "Bạn đọc ra hành trình từ cái chết tới sự sống: từ bộ xương nằm dưới lên tới thập giá trên cao.", q("Q3C.2_A")),
   ("Từ con người tới thiêng liêng", "Bạn đọc ra hành trình từ con người tới điều thiêng liêng: từ người quỳ lên những nhân vật trong vòm.", q("Q3C.2_B")),
   ("Từ thấp tới cao", "Bạn thấy một bậc thang từ thấp tới cao, mỗi tầng một vị trí, như một trật tự của thế giới.", q("Q3C.2_C")),
 ], fb="Đọc tranh theo chiều dọc biến bức tường thành một con đường."),
 "Q3C.2_A": Q("Nhớ lại một khoảnh khắc bạn nghĩ về cái chết rồi lại nghĩ về điều khiến mình hy vọng, cảm giác ấy có giống hành trình trong tranh không?", [
   ("Có, rất giống", "Bạn nhận ra hành trình ấy trong chính mình: đi từ nỗi sợ tới một điều làm mình vững lại.", None),
   ("Có, nhưng không theo trật tự như vậy", "Bạn thấy ngoài đời cảm xúc lẫn lộn hơn, không đi thẳng từng bậc như trên bức tường.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Hai người quỳ ở bậc thấp, các vị thánh ở bậc cao. Bạn thấy người xem đứng ở bậc nào?", [
   ("Thấp hơn cả người quỳ", "Bạn đặt người xem ở bậc thấp nhất, ngang với ngôi mộ, nơi bộ xương nằm ngay trước mắt.", None),
   ("Ngang với người quỳ", "Bạn thấy người xem ngang với người quỳ, như cũng đang quỳ cầu nguyện cùng họ.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ lại; bạn thử nhớ lại bộ xương nằm ngang tầm mắt mình ở đâu nhé.", None),
 ], fb="Vị trí của người xem trong hành trình dọc là một câu hỏi thú vị.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Một bậc thang từ thấp tới cao, như một trật tự của thế giới. Bạn thấy trật tự ấy chặt chẽ như thế nào?", [
   ("Như một bài toán", "Bạn thấy trật tự ấy như một bài toán, mỗi nhân vật có đúng một chỗ, không ai lệch khỏi trục.", None),
   ("Như một bài giảng", "Bạn thấy nó như một bài giảng, mỗi bậc là một điều người xem được nhắc nhở.", None),
   ("Quá cứng nhắc", "Bạn thấy trật tự ấy hơi cứng, cảm xúc như bị xếp vào khuôn của những đường thẳng.", None),
 ], fb="Có người so bức tranh này với một phép chứng minh toán học.", d=q("Q3C.6"),
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì", "C10")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một hành trình từ dưới lên. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy bức tranh rõ nghĩa hơn khi các tầng nối với nhau thành một con đường.", b("BRANCH_3E")),
   ("Mình thấy nó bớt đáng sợ", "Bạn thấy bộ xương bớt đáng sợ, vì giờ nó chỉ là bậc đầu tiên của một hành trình đi lên.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó đã có thêm các chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại bộ xương", "Bạn muốn quay lại bộ xương, mình cùng nhìn lại phần dưới cùng của bức tường nhé.", b("BRANCH_2D")),
 ], fb="Đọc một bức tranh như một con đường thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C3"]}),
   ("Vì sao trần vòm trông sâu như thật?", "", q("Q3D.2_B"), {"context": ["C2", "C8"]}),
   ("Các nhân vật là ai?", "", q("Q3D.2_C"), {"context": ["C7", "C5"]}),
   ("Hàng chữ trên ngôi mộ nói gì?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Dải trống ở giữa từng là gì?", "", q("Q3D.2_E"), {"context": ["C4"]}),
   ("Bức tranh đã trải qua những gì?", "", q("Q3D.2_F"), {"context": ["C9", "C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một họa sĩ mất khi mới hơn hai mươi sáu tuổi lại để lại một bước ngoặt lớn như vậy. Bạn nghĩ gì?", [
   ("Thật đáng tiếc", "Bạn thấy tiếc cho một đời quá ngắn, khi chỉ ngần ấy năm mà người vẽ đã đổi được cách nhìn của cả một thành phố.", S4),
   ("Thật phi thường", "Bạn thấy điều phi thường: một người trẻ như vậy đã để lại một bức tường mà người ta còn học theo rất lâu sau.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác, mình cùng xem thêm những câu chuyện quanh bức tranh nhé.", q("Q3D.1")),
 ], fb="Biết người vẽ giúp mình trân trọng bức tranh hơn."),
 "Q3D.2_B": Q("Đọc về phép phối cảnh xong, bạn có muốn tự kiểm tra lại trần vòm không?", [
   ("Có", "Mình cùng quay lại trần vòm kẻ ô nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Thấy tận mắt một điều vừa đọc làm mình nhớ nó lâu hơn."),
 "Q3D.2_C": Q("Hai người quỳ được vẽ to bằng các vị thánh, điều mới lạ thời ấy. Bạn thấy điều đó thế nào?", [
   ("Táo bạo", "Bạn thấy điều táo bạo: những người đặt vẽ đứng ngang hàng với các vị thánh, ngay trước mắt mọi người.", S4),
   ("Nhân văn", "Bạn đọc ra tinh thần coi trọng con người: người thường được vẽ to, rõ, có gương mặt riêng.", S4),
   ("Mình muốn nhìn lại họ", "Bạn muốn nhìn lại hai người quỳ, mình cùng quay lại phần người đứng và người quỳ nhé.", b("BRANCH_2C")),
 ], fb="Tỉ lệ của nhân vật cũng là một tuyên bố về giá trị con người."),
 "Q3D.2_D": Q("'Ta đã từng là những gì các ngươi đang là, và những gì ta đang là, các ngươi rồi cũng sẽ là.' Bạn cảm thấy thế nào khi đọc câu ấy?", [
   ("Rùng mình", "Bạn rùng mình trước một câu nói quá thẳng thắn, và nó nằm ngay trên bộ xương mà bạn đã nhìn.", None),
   ("Suy ngẫm", "Bạn đọc câu ấy như lời nhắc sống sao cho có ý nghĩa, khi biết ai rồi cũng nằm xuống như vậy.", None),
   ("Bình thản", "Bạn đón câu ấy bình thản, như một sự thật đơn giản mà bức tranh chỉ nói ra thành lời.", None),
 ], fb="Một câu viết gần sáu trăm năm trước vẫn nói được với người hôm nay.", d=S4),
 "Q3D.2_E": Q("Dải trống giữa tranh từng có một bàn thờ thật, để thật và giả hòa vào nhau. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất khéo", "Bạn thấy ý tưởng ấy rất khéo: một gờ đá thật nhô ra làm phần kiến trúc vẽ phía trên càng như thật.", S4),
   ("Tiếc vì nay không còn", "Bạn tiếc vì ngày nay không còn thấy được hiệu ứng trọn vẹn khi thật và giả hòa vào nhau.", S4),
   ("Mình muốn nhìn lại dải trống", "Bạn muốn nhìn lại dải trống ấy, mình cùng quay xuống phần dưới cùng nhé.", b("BRANCH_2D")),
 ], fb="Bức tranh từng là một phần của cả một không gian, không chỉ là hình trên tường."),
 "Q3D.2_F": Q("Bức tranh từng bị che hàng trăm năm, bị cắt đôi, rồi được ghép lại. Biết vậy, bạn nhìn bức tranh có khác không?", [
   ("Quý giá hơn", "Bạn thấy bức tranh quý hơn khi biết nó đã sống sót qua những lần bị che, bị cắt, rồi được ghép lại.", S4),
   ("Mình hiểu vì sao có chỗ phai màu", "Bạn giờ đã có lời giải thích cho những chỗ phai màu và loang lổ mà bạn thấy ngay từ đầu.", S4),
   ("Không khác nhiều", "Bạn vẫn nhìn bức tranh như trước, vì điều nó nói không phụ thuộc vào những gì nó đã trải qua.", S4),
 ], fb="Hành trình của một bức tranh cũng là một phần câu chuyện của nó."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt bộ xương", "Bạn nhìn từ bộ xương: từ dưới đó, mọi người phía trên rồi cũng sẽ nằm xuống như mình.", None),
   ("Qua mắt người quỳ", "Bạn nhìn qua mắt người quỳ: phía trên là điều mình cầu xin, và mình vẫn ở ngoài khung vòm.", None),
   ("Qua mắt Chúa Cha", "Bạn nhìn từ người đứng cao nhất: mọi thứ đều ở phía trước và phía dưới, trong vòng tay của mình.", None),
   ("Qua mắt người họa sĩ", "Bạn nhìn qua mắt người vẽ: bức tường phẳng là một bài toán, phải làm sao để người xem tin có chiều sâu.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc của mình, một nguồn hiểu tranh rất thật, nhất là trước một bức tường nặng như vậy.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào những gì đã đọc, và thông tin ấy giúp bạn nhìn rõ hơn những gì vốn có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, thông tin đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã dừng lại ở trục giữa, nơi người đứng phía sau, chim bồ câu và thập giá xếp thành một đường.",
  "Bạn đã nhìn trần vòm thật kỹ, những ô vuông nhỏ dần làm bức tường phẳng như lõm sâu vào.",
  "Bạn đã để ý những người đứng và người quỳ, những người nối cảnh thiêng với người đứng xem.",
  "Bạn đã nhìn thẳng vào bộ xương dưới cùng, một lời nhắc mà nhiều người muốn lướt qua.",
  "Bạn nhớ cách khung kiến trúc, màu sắc và ánh sáng biến một bức tường thành một không gian.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
