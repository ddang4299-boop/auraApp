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
   "content": "Masaccio vẽ bức bích họa này khoảng 1425–1426 trên tường nhà thờ dòng Đa Minh Santa Maria Novella ở Florence. Ông mất cuối năm 1428 khi mới 26 hoặc 27 tuổi, để lại không nhiều tác phẩm. Đây là một trong những bức tranh lớn đầu tiên của thời Phục Hưng dùng phép phối cảnh đường thẳng."},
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
   ("Như thật, như có chiều sâu", "Cảm giác ấy có cơ sở: trần vòm như khoét sâu vào tường.", q("Q1.1_A")),
   ("Trang nghiêm, nặng nề", "Thập giá, bộ xương, những gương mặt lặng: mọi thứ đều nghiêm trang.", q("Q1.1_B")),
   ("Cân đối, chính xác", "Hai bên đối xứng hoàn hảo, như được đo bằng thước.", q("Q1.1_C")),
   ("Hơi đáng sợ", "Bộ xương dưới cùng làm nhiều người giật mình.", q("Q1.1_D")),
   ("Thiêng liêng", "Một trục thẳng từ trên xuống: một cảm giác rất thiêng.", q("Q1.1_E")),
   ("Cũ, phai màu", "Bạn để ý đúng: bức bích họa đã qua nhiều thế kỷ và nhiều lần sửa chữa.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng tầng nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác chiều sâu thường đến từ những đường thẳng. Bạn thấy nó rõ nhất ở đâu?", [
   ("Trần vòm kẻ ô", "Các ô vuông nhỏ dần như một đường hầm sâu.", b("BRANCH_2B")),
   ("Những cột hai bên", "Các cột như đứng trước, các vòm như lùi sau.", b("BRANCH_2E"), CL),
   ("Người quỳ ở phía trước", "Hai người quỳ như ở ngay ngoài bức tường.", b("BRANCH_2C")),
   ("Ngôi mộ phía dưới", "Ngôi mộ như nằm trong một hốc tường thật.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem chiều sâu ấy được tạo ra thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Vẻ trang nghiêm thường đến từ những chi tiết cụ thể. Bạn thấy nó rõ nhất ở đâu?", [
   ("Thập giá ở giữa", "Thập giá là trung tâm của bức tranh.", b("BRANCH_2A")),
   ("Những gương mặt lặng", "Không ai cười, không ai khóc.", b("BRANCH_2C")),
   ("Bộ xương dưới cùng", "Một lời nhắc về cái chết.", b("BRANCH_2D")),
   ("Kiến trúc trang trọng", "Những cột và vòm như trong một nhà thờ lớn.", b("BRANCH_2B")),
 ], fb="Mình cùng xem sự trang nghiêm ấy được dựng nên thế nào nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự cân đối thường đến từ cách sắp xếp. Bạn thấy điều gì làm bức tranh cân đối nhất?", [
   ("Trục dọc ở giữa", "Chúa Cha, chim bồ câu, thập giá xếp thành một đường thẳng.", b("BRANCH_2A")),
   ("Các nhân vật hai bên", "Hai người đứng, hai người quỳ đối xứng hai bên.", b("BRANCH_2C")),
   ("Trần vòm đều đặn", "Các ô vuông xếp đều như lưới.", b("BRANCH_2B")),
   ("Khung kiến trúc", "Cột, vòm, gờ: một khung hình học chặt chẽ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự cân đối ấy được tính toán thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cảm giác đáng sợ thường đến từ một chi tiết. Bạn muốn nhìn kỹ điều gì?", [
   ("Bộ xương", "Mình cùng nhìn bộ xương và ngôi mộ nhé.", b("BRANCH_2D")),
   ("Thập giá", "Mình cùng nhìn thập giá và những người phía sau nhé.", b("BRANCH_2A")),
   ("Bóng tối trong tranh", "Mình cùng xem ánh sáng và bóng tối nhé.", b("BRANCH_2E"), CL),
   ("Gương mặt những người đứng", "Những gương mặt nghiêm trang có làm bạn sợ không?", b("BRANCH_2C")),
 ], fb="Cảm giác sợ có thể là bước đầu để hiểu thông điệp của bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự thiêng liêng hiện rõ nhất ở đâu, theo bạn?", [
   ("Nhân vật cao nhất", "Một nhân vật râu trắng đứng phía sau, cao nhất.", b("BRANCH_2A")),
   ("Chim bồ câu", "Một chim bồ câu trắng nhỏ giữa hai nhân vật.", b("BRANCH_2A")),
   ("Người phụ nữ chỉ tay", "Một người phụ nữ nhìn ra và chỉ tay lên thập giá.", b("BRANCH_2C")),
   ("Trần vòm như bầu trời", "Trần vòm như một bầu trời có trật tự.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm xem sự thiêng liêng ấy được vẽ thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Khi thấy những vết cũ và chỗ phai màu, bạn muốn nhìn vào điều gì trước?", [
   ("Những chỗ còn rõ", "Gương mặt và thân người ở giữa vẫn khá rõ.", b("BRANCH_2A")),
   ("Phần trần vòm", "Trần vòm vẫn giữ được ảo giác chiều sâu.", b("BRANCH_2B")),
   ("Phần dưới cùng", "Phần ngôi mộ bị mất nhiều màu nhất.", b("BRANCH_2D")),
   ("Dấu vết thời gian", "Những mảng màu khác nhau là dấu vết sửa chữa.", b("BRANCH_2E"), CL),
 ], fb="Một bức tranh cũ vẫn kể được rất nhiều nếu mình nhìn đủ chậm.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Trục giữa", "Mình cùng nhìn thập giá và những người phía sau nhé.", b("BRANCH_2A")),
   ("Phần trên cao", "Mình cùng nhìn trần vòm kẻ ô nhé.", b("BRANCH_2B")),
   ("Những người hai bên", "Mình cùng nhìn người đứng và người quỳ nhé.", b("BRANCH_2C")),
   ("Phần dưới cùng", "Mình cùng nhìn bộ xương và ngôi mộ nhé.", b("BRANCH_2D")),
   ("Khung kiến trúc và ánh sáng", "Mình cùng lùi lại nhìn cả bức tường nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn trục ở giữa: nhân vật râu trắng phía sau, chim bồ câu và thập giá nhé. Điều gì giữ mắt bạn lại đầu tiên?", [
   ("Người râu trắng đứng phía sau", "Một người râu trắng đứng sau, hai tay đỡ thập giá.", q("Q2A.2_A")),
   ("Chim bồ câu nhỏ", "Một chim bồ câu trắng bay giữa đầu người râu trắng và thập giá.", q("Q2A.2_B")),
   ("Người trên thập giá", "Người trên thập giá với thân hình được vẽ rất thật.", q("Q2A.2_C")),
   ("Ba nhân vật thành một đường", "Ba nhân vật như xếp thẳng trên một trục dọc.", q("Q2A.2_B")),
 ], fb="Trục giữa là trái tim của bức bích họa."),
 "Q2A.2_A": Q("Bạn thử nhìn người râu trắng: đứng trên một gờ cao, hai tay dang ra đỡ thập giá, mắt nhìn thẳng. Ông trông như thế nào?", [
   ("Uy nghiêm", "Một nhân vật quyền năng đứng trên tất cả.", None),
   ("Bình thản", "Gương mặt không xao động.", None),
   ("Nghiêm khắc", "Ánh mắt nhìn thẳng không chút mềm mỏng.", None),
   ("Che chở", "Hai tay như đang nâng đỡ.", None),
 ], fb="Nhân vật phía sau là đỉnh của trục dọc, nơi mọi thứ bắt đầu.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi các nhân vật là ai", "C7")),
 "Q2A.3_A": Q("Bạn thử để ý chân người râu trắng: theo bạn, ông đang đứng ở đâu trong không gian ấy?", [
   ("Khó xác định", "Ông như đứng trên một gờ không rõ ở đâu trong căn phòng.", None),
   ("Trên một gờ cao phía sau", "Ông đứng trên một bệ cao ở cuối không gian.", None),
   ("Như không đứng ở đâu cả", "Ông như lơ lửng, không thuộc về căn phòng đo đếm được.", None),
   ("Mình chưa để ý", "Thử nhìn chân ông, so với chiều sâu của trần vòm nhé.", None),
 ], fb="Có lẽ họa sĩ cố ý để nhân vật cao nhất không thuộc hẳn về không gian đo đếm được.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho nhân vật phía sau một từ, bạn chọn từ nào?", [
   ("Vững chãi", "Như cột trụ của cả bức tranh.", None),
   ("Xa cách", "Như ở một thế giới khác.", None),
   ("Bao dung", "Hai tay dang rộng như ôm lấy.", None),
   ("Bí ẩn", "Không biết ông đứng ở đâu, nghĩ gì.", None),
 ], fb="Đặt tên cho một nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Chim bồ câu nhỏ nằm ngay giữa người râu trắng và thập giá. Bạn nghĩ nó có vai trò gì?", [
   ("Nối hai nhân vật", "Như sợi dây nối người phía trên và người trên thập giá.", None),
   ("Một biểu tượng", "Chim bồ câu thường mang ý nghĩa thiêng liêng.", None),
   ("Mình không để ý trước đó", "Chim bồ câu khá nhỏ, thử nhìn ngay dưới râu người phía sau nhé.", None),
   ("Như hơi thở giữa hai người", "Một hình ảnh rất đẹp: chim bồ câu như hơi thở nối hai nhân vật.", None),
 ], fb="Ba hình ảnh xếp theo trục dọc kể một ý niệm khó vẽ nhất của đức tin.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi chim bồ câu là gì", "C7")),
 "Q2A.3_B": Q("Ba nhân vật trên một trục thẳng, mà tên bức tranh là 'Ba Ngôi'. Bạn nghĩ họa sĩ muốn nói gì bằng trục thẳng ấy?", [
   ("Ba mà là một", "Ba hình ảnh trên cùng một đường như là một thể thống nhất.", None),
   ("Một thứ tự từ trên xuống", "Từ trên cao đi xuống tới con người.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Một đường thẳng có thể chứa cả một ý niệm thần học.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Bạn thử nhìn thân hình người trên thập giá: cơ bắp, xương sườn, đầu gục xuống. Bạn thấy họa sĩ vẽ thế nào?", [
   ("Rất thật", "Như một cơ thể người thật, có sức nặng.", None),
   ("Bình thản", "Không có dấu hiệu đau đớn dữ dội.", None),
   ("Đau buồn", "Đầu gục xuống làm bức tranh buồn.", None),
 ], fb="Masaccio nổi tiếng vì vẽ con người có sức nặng và khối thật.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Người trên thập giá được vẽ như một người thật, ở giữa một kiến trúc rất thật. Bạn thấy điều đó làm câu chuyện gần hơn hay xa hơn?", [
   ("Gần hơn", "Câu chuyện như xảy ra ngay trước mặt mình.", b("BRANCH_3B")),
   ("Vừa gần vừa xa", "Gần vì thật, xa vì vẫn là điều thiêng liêng.", b("BRANCH_3C")),
   ("Xa hơn", "Vẫn là một cảnh thiêng liêng không chạm tới được.", b("BRANCH_3A")),
   ("Mình muốn nhìn lại kiến trúc", "Mình cùng nhìn trần vòm kẻ ô nhé.", b("BRANCH_2B")),
 ], fb="Sự chân thật là cách đưa điều thiêng liêng lại gần người xem."),
}

B2B = {
 "Q2B.1": Q("Mình cùng nhìn lên trần vòm kẻ ô phía trên nhé. Điều gì ở trần vòm thu hút bạn đầu tiên?", [
   ("Các ô vuông nhỏ dần", "Những ô vuông nhỏ dần về phía sâu.", q("Q2B.2_A")),
   ("Những bông hoa trong ô", "Mỗi ô có một bông hoa nhỏ ở giữa.", q("Q2B.2_B")),
   ("Như một đường hầm", "Trần vòm như một đường hầm khoét vào tường.", q("Q2B.2_A")),
   ("Màu đỏ và xanh", "Các ô có màu xen kẽ rất rõ.", q("Q2B.2_B")),
 ], fb="Trần vòm là nơi thể hiện rõ nhất phát minh mới của thời Phục Hưng."),
 "Q2B.2_A": Q("Bạn thử dõi theo các đường của trần vòm: chúng thu nhỏ dần về phía sau. Mắt bạn bị kéo vào sâu tới đâu?", [
   ("Rất sâu, như một căn phòng phía sau", "Như có một nhà nguyện thật phía sau bức tường.", None),
   ("Tới bức tường phía sau người râu trắng", "Không gian kết thúc ở bức tường cuối.", None),
   ("Mình không thấy sâu lắm", "Thử nheo mắt, nhìn từ xa một chút nhé.", None),
 ], fb="Đây là một trong những bức tranh lớn đầu tiên dùng phép phối cảnh mới.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi về phối cảnh, chiều sâu", "C2")),
 "Q2B.3_A": Q("Bức tranh vẽ trên một bức tường phẳng. Vậy mà người ta nói nó như một cái lỗ khoét vào tường. Bạn thấy điều đó thế nào?", [
   ("Kỳ diệu", "Một mặt phẳng biến thành một căn phòng.", None),
   ("Như ảo thuật", "Một trò đánh lừa con mắt rất khéo.", None),
   ("Bình thường với mình", "Ngày nay ta quen với ảnh 3D, nhưng thời ấy đây là điều mới lạ.", None),
   ("Mình muốn đứng xa để thử", "Đứng xa hơn, ảo giác chiều sâu càng rõ.", None),
 ], fb="Thời ấy, tạo được chiều sâu thật trên tường là một bước ngoặt lớn.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu trần vòm được vẽ phẳng, các ô vuông bằng nhau, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất chiều sâu", "Các nhân vật sẽ như dán lên tường.", None),
   ("Giống tranh thời trước", "Như những bức tranh phẳng của thời Trung cổ.", None),
   ("Không khác mấy", "Với bạn, các nhân vật đã đủ làm bức tranh có ý nghĩa.", None),
 ], fb="Thử đổi một yếu tố là cách thấy nó quan trọng thế nào.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử nhìn kỹ các ô vuông: mỗi ô có một bông hoa nhỏ ở giữa, màu xen kẽ. Bạn thấy chi tiết ấy thế nào?", [
   ("Tỉ mỉ", "Từng bông hoa đều được thu nhỏ đúng tỉ lệ.", None),
   ("Sang trọng", "Như trần của một công trình La Mã cổ.", None),
   ("Mình không nhìn rõ", "Các ô khá nhỏ và đã phai, thử phóng to nhé.", None),
 ], fb="Những bông hoa thu nhỏ dần là cách chứng minh phối cảnh đúng.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Trần vòm, cột trụ và vòm cung giống kiến trúc La Mã cổ. Bạn nghĩ vì sao họa sĩ chọn kiểu kiến trúc ấy?", [
   ("Để tôn vinh quá khứ huy hoàng", "Thời Phục Hưng rất ngưỡng mộ La Mã cổ.", None),
   ("Để tạo sự vững chãi", "Kiến trúc La Mã gợi sự bền vững.", None),
   ("Mình không chắc", "Không chắc cũng không sao, mình có thể tìm hiểu ở phần sau.", None),
 ], fb="Kiến trúc trong tranh là lời tuyên bố về một thời đại mới nhìn về quá khứ.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết về kiến trúc", b("BRANCH_3D"))),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn bốn người hai bên nhé: hai người đứng trong vòm, hai người quỳ ngoài vòm. Điều gì thu hút bạn đầu tiên?", [
   ("Người phụ nữ chỉ tay", "Người phụ nữ bên trái nhìn ra và chỉ tay lên thập giá.", q("Q2C.2_A")),
   ("Người đàn ông nhìn lên", "Người đàn ông trẻ bên phải ngước nhìn lên thập giá.", q("Q2C.2_B")),
   ("Hai người quỳ", "Hai người quỳ ở ngoài cùng, chắp tay cầu nguyện.", q("Q2C.2_C")),
   ("Áo đỏ của người quỳ", "Người quỳ bên trái mặc áo đỏ nổi bật.", q("Q2C.2_C")),
 ], fb="Bốn người hai bên là những người đứng giữa người xem và điều thiêng liêng."),
 "Q2C.2_A": Q("Bạn thử nhìn người phụ nữ bên trái: không nhìn thập giá mà nhìn ra phía bạn, tay chỉ lên. Bạn cảm thấy thế nào?", [
   ("Như được mời nhìn lên", "Như bà đang nói: hãy nhìn kìa.", None),
   ("Như bị nhắc nhở", "Ánh mắt nghiêm trang như đang nhắc mình điều gì.", None),
   ("Buồn", "Gương mặt bà có nỗi buồn lặng lẽ.", None),
 ], fb="Người phụ nữ là cầu nối giữa người xem và trục thiêng liêng.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người phụ nữ nhìn ra, người đàn ông nhìn lên. Bạn thấy hai cách nhìn ấy kể điều gì?", [
   ("Một người hướng dẫn, một người chiêm ngưỡng", "Hai vai trò khác nhau trước thập giá.", None),
   ("Một người nói với con người, một người nói với Chúa", "Hai hướng của lời cầu nguyện.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại nhé.", None),
 ], fb="Hướng nhìn của mỗi nhân vật là một phần của câu chuyện.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Người đàn ông trẻ ngước nhìn lên thập giá, hai tay chắp. Bạn đọc thấy gì ở người ấy?", [
   ("Thành kính", "Một sự chiêm ngưỡng sâu sắc.", None),
   ("Đau buồn", "Như đang nhìn người mình yêu thương chịu đau khổ.", None),
   ("Bình thản", "Một gương mặt lặng lẽ, không xao động.", None),
 ], fb="Ánh nhìn lên của người đàn ông dẫn mắt người xem lên trên.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi hai người đứng là ai", "C7")),
 "Q2C.2_C": Q("Bạn thử so hai người quỳ với hai người đứng: họ to bằng nhau. Bạn thấy điều đó thế nào?", [
   ("Lạ, vì người thường thường được vẽ nhỏ hơn", "Thời ấy người đặt vẽ thường được vẽ nhỏ hơn các thánh.", None),
   ("Tự nhiên", "Ai cũng là người, nên to như nhau.", None),
   ("Mình chưa để ý", "Thử so chiều cao đầu của người quỳ và người đứng nhé.", None),
 ], fb="Vẽ người đặt vẽ to bằng các thánh là một điều mới mẻ của bức tranh này.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi hai người quỳ là ai", "C5")),
 "Q2C.3_C": Q("Hai người quỳ ở ngoài khung vòm, gần người xem hơn. Bạn nghĩ vị trí ấy nói gì về họ?", [
   ("Họ là người như mình", "Họ ở cùng thế giới với người xem.", None),
   ("Họ là cầu nối", "Đứng giữa người xem và các nhân vật thánh.", None),
   ("Họ được ưu ái", "Được ở gần điều thiêng liêng hơn người xem.", None),
 ], fb="Vị trí của người đặt vẽ vừa khiêm nhường vừa có chút đặc quyền.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn xuống phần dưới cùng, nơi có một bộ xương nằm trên quan tài nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hình người nằm trên quan tài", "Một bộ xương người nằm dài trên một quan tài đá.", q("Q2D.2_A")),
   ("Hàng chữ phía trên", "Một hàng chữ như được khắc vào tường phía trên bộ xương.", q("Q2D.2_B")),
   ("Hốc tường tối", "Bộ xương nằm trong một hốc tối như hầm mộ.", q("Q2D.2_C")),
   ("Khoảng trống giữa hai phần", "Giữa ngôi mộ và phần trên có một dải trống ngang.", q("Q2D.2_C")),
 ], fb="Phần dưới cùng là lời nhắc nghiêm khắc nhất của bức tranh."),
 "Q2D.2_A": Q("Bạn thử nhìn bộ xương: nằm thẳng, trơ trụi. Bạn cảm thấy thế nào khi nhìn nó?", [
   ("Sợ hãi", "Hình ảnh cái chết luôn gây cảm giác rùng mình.", None),
   ("Suy ngẫm", "Như một lời nhắc rằng ai rồi cũng thế.", None),
   ("Bình thản", "Một sự thật tự nhiên của đời người.", None),
   ("Tò mò", "Mình muốn biết vì sao nó lại nằm trong một bức tranh thờ.", None),
 ], fb="Bộ xương trong tranh tôn giáo là lời nhắc về cái chết, gọi là memento mori.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Bộ xương nằm ngay tầm mắt người xem, còn thập giá ở trên cao. Bạn nghĩ vì sao họa sĩ đặt chúng như vậy?", [
   ("Cái chết ở gần, cứu rỗi ở trên", "Như một lời nhắc: hãy ngước lên.", None),
   ("Để người xem đối mặt với cái chết trước", "Người xem phải nhìn bộ xương trước tiên.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Thứ tự từ dưới lên trên là một hành trình mà bức tranh muốn người xem đi qua.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về kích thước, tầm mắt", "C3")),
 "Q2D.2_B": Q("Hàng chữ phía trên bộ xương là một câu tiếng Ý cổ. Bạn đoán nó nói gì?", [
   ("Một lời nhắc về cái chết", "Một câu dành cho người còn sống.", None),
   ("Tên của người nằm đó", "Như bia mộ ghi tên người đã mất.", None),
   ("Một lời cầu nguyện", "Như lời xin cho linh hồn được bình an.", None),
   ("Mình không đoán được", "Không sao, mình sẽ cùng tìm hiểu ở phần sau.", None),
 ], fb="Hàng chữ là lời bộ xương 'nói' với người xem.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi hàng chữ nói gì", "C6")),
 "Q2D.3_B": Q("Nếu bộ xương có thể nói với bạn một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Tôi từng như bạn", "Một câu nhắc rằng mình và bộ xương không khác nhau.", None),
   ("Hãy sống tốt", "Một lời khuyên dành cho người còn sống.", None),
   ("Mình không đoán được", "Không sao, hàng chữ thật sẽ trả lời câu hỏi này.", None),
 ], fb="Đặt lời cho bộ xương là cách nghe bài học của bức tranh.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết hàng chữ thật nói gì", b("BRANCH_3D"))),
 "Q2D.2_C": Q("Bộ xương nằm trong một hốc tối, như dưới sàn nhà thờ. Bạn thấy họa sĩ vẽ hốc ấy thế nào?", [
   ("Như một hầm mộ thật", "Như nhìn xuống một hầm mộ dưới sàn.", None),
   ("Như một cái giường đá", "Quan tài như một chiếc giường lạnh lẽo.", None),
   ("Như một tấm gương", "Hầm mộ như phản chiếu chính người xem đứng trước nó.", None),
   ("Tối và lạnh", "Bóng tối làm phần dưới tách hẳn phần trên.", None),
   ("Mình không nhìn rõ", "Phần này bị mất màu nhiều, thử phóng to nhé.", None),
 ], fb="Hốc tối phía dưới được vẽ như nhìn từ trên xuống, khác hẳn trần vòm nhìn từ dưới lên.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Giữa ngôi mộ và phần trên có một dải trống ngang. Bạn đoán dải ấy từng dùng để làm gì?", [
   ("Một bàn thờ", "Có thể từng có một gờ đá thật nhô ra làm bàn thờ.", None),
   ("Một khoảng ngăn cách", "Như ranh giới giữa cái chết và sự sống.", None),
   ("Chỉ là phần bị hỏng", "Có thể phần ấy đã mất theo thời gian.", None),
 ], fb="Dải trống ấy từng là nơi thật và giả gặp nhau.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về dải trống giữa", "C4")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn khung kiến trúc bao quanh mọi nhân vật nhé. Bạn thấy khung ấy giống gì?", [
   ("Một cổng vòm lớn", "Như một khải hoàn môn La Mã.", None),
   ("Một nhà nguyện nhỏ", "Như một nhà nguyện khoét vào tường.", None),
   ("Một sân khấu", "Các nhân vật như đứng trên sân khấu đá.", None),
   ("Một khung bao quanh cảnh thánh", "Kiến trúc làm khung cho cảnh thiêng liêng ở giữa.", None),
 ], fb="Khung kiến trúc biến một bức tường phẳng thành một không gian.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về kiến trúc", "C8")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Đỏ và xanh xen kẽ", "Đỏ và xanh xuất hiện ở áo và ở trần vòm.", None),
   ("Màu da của người trên thập giá", "Một mảng sáng dọc ở giữa.", None),
   ("Màu đá xám", "Màu kiến trúc làm nền cho mọi thứ.", None),
   ("Mọi màu đều đã nhạt", "Thời gian đã làm màu phai nhiều, nhưng các mảng chính vẫn còn.", None),
 ], fb="Màu sắc lặp lại giúp mắt đi lại giữa các tầng của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi ánh sáng chiếu vào trong bức tranh. Theo bạn, ánh sáng từ đâu tới?", [
   ("Từ bên trái", "Các nhân vật được chiếu sáng từ một phía.", q("Q2E.3_A")),
   ("Từ phía trước", "Như ánh sáng từ chỗ người xem chiếu vào.", q("Q2E.3_A")),
   ("Từ trên cao", "Như ánh sáng rơi xuống từ trần vòm.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn các cột nhé.", q("Q2E.3_C")),
 ], fb="Tìm nguồn sáng giúp hiểu không gian được dựng thế nào.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu từ một phía làm các thân người có sáng có tối. Điều đó làm họ trông thế nào?", [
   ("Có khối, như tượng", "Sáng tối làm các thân người nổi khối.", None),
   ("Như đang ở trong nhà thờ thật", "Như ánh sáng của chính nhà thờ chiếu vào.", None),
   ("Mình chưa để ý", "Thử so hai bên gương mặt một nhân vật nhé.", None),
 ], fb="Ánh sáng có hướng là cách Masaccio làm con người trong tranh có sức nặng thật.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Nếu ánh sáng rơi từ trên cao, bạn thấy nó gợi điều gì?", [
   ("Ánh sáng thiêng liêng", "Ánh sáng từ trên cao như từ thiên đường.", None),
   ("Ánh sáng tự nhiên", "Như ánh sáng qua cửa sổ cao của nhà thờ.", None),
   ("Mình chưa chắc", "Không chắc cũng không sao, mình nhìn kỹ hơn nhé.", None),
 ], fb="Ánh sáng có thể vừa thật vừa mang ý nghĩa tượng trưng.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn các cột hai bên và mép vòm: có chỗ màu khác hẳn chỗ khác. Bạn nghĩ vì sao?", [
   ("Vì được vẽ lại sau", "Những mảng màu khác là dấu vết sửa chữa qua nhiều thế kỷ.", None),
   ("Vì ánh sáng chiếu khác", "Với bạn, đó là hiệu ứng ánh sáng.", None),
   ("Mình chưa để ý", "Thử nhìn kỹ mép ngoài của khung kiến trúc nhé.", None),
 ], fb="Một bức bích họa cũ mang theo cả lịch sử những lần được cứu và sửa.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về lịch sử, phục chế", "C9")),
 "Q2E.4": Q("Trần vòm được nhìn từ dưới lên, còn ngôi mộ được nhìn từ trên xuống. Bạn thấy điều ấy làm gì cho người xem?", [
   ("Đặt người xem ở giữa", "Như mình đứng giữa trời và đất.", None),
   ("Tạo cảm giác như thật", "Như mình đang thật sự đứng trong nhà thờ.", None),
   ("Mình chưa thấy sự khác nhau", "Thử nhìn lại: trần vòm thấy mặt dưới, ngôi mộ thấy mặt trên.", None),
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
   ("Trang nghiêm", "Mọi thứ đều nghiêm trang, không một nét đùa.", q("Q3A.2_A")),
   ("Suy ngẫm", "Bộ xương và hàng chữ khiến người xem phải nghĩ.", q("Q3A.2_B")),
   ("Đau buồn", "Thập giá và những gương mặt buồn lặng.", q("Q3A.2_C")),
   ("Hy vọng", "Từ cái chết phía dưới hướng lên sự cứu rỗi phía trên.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Mỗi tầng một cảm xúc khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự trang nghiêm hiện rõ nhất ở đâu?", [
   ("Ở trục giữa", "Ba nhân vật thẳng hàng như một nghi lễ.", None),
   ("Ở kiến trúc", "Cột và vòm đá như một thánh đường.", None),
   ("Ở những gương mặt lặng", "Không ai biểu lộ cảm xúc mạnh.", None),
 ], fb="Sự trang nghiêm có thể đến từ con người hay từ không gian.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự suy ngẫm hướng về điều gì, theo bạn?", [
   ("Về cái chết", "Ai rồi cũng sẽ như bộ xương.", None),
   ("Về cách sống", "Biết mình sẽ chết, mình sống thế nào?", None),
   ("Về đức tin", "Điều gì giúp con người vượt qua cái chết?", None),
 ], fb="Bức tranh được vẽ để người xem dừng lại và suy ngẫm.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự suy ngẫm ấy rõ hơn. Đó là chi tiết nào?", [
   ("Hàng chữ trên ngôi mộ", "Lời nhắc trực tiếp nhất dành cho người xem.", q("Q3A.4")),
   ("Ánh mắt người phụ nữ", "Ánh mắt nhìn ra như đặt câu hỏi.", q("Q3A.4")),
   ("Hành trình từ dưới lên", "Cả bức tranh là một con đường, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Nỗi đau buồn hiện rõ nhất ở ai?", [
   ("Người trên thập giá", "Đầu gục xuống, thân người chịu đau.", None),
   ("Người phụ nữ", "Gương mặt bà mang nỗi buồn lặng lẽ.", None),
   ("Người đàn ông trẻ", "Ánh mắt ngước lên đầy xót xa.", None),
 ], fb="Nỗi buồn trong tranh được diễn tả rất kìm nén.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Nếu có hy vọng, bạn thấy nó nằm ở đâu?", [
   ("Ở phía trên cao", "Trục thiêng liêng phía trên là lời hứa.", None),
   ("Ở những người quỳ cầu nguyện", "Lời cầu nguyện là hy vọng.", None),
   ("Ở ánh sáng", "Ánh sáng chiếu lên các nhân vật như một niềm tin.", None),
 ], fb="Hy vọng trong bức tranh này luôn đi kèm với lời nhắc về cái chết.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ dưới lên trên, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ sợ hãi tới hy vọng", "Từ bộ xương lên tới thập giá và Chúa Cha.", None),
   ("Từ con người tới thiêng liêng", "Từ người quỳ lên tới các nhân vật thánh.", None),
   ("Mình chưa thấy quy luật", "Thử đi chậm từ dưới lên một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc theo chiều dọc là đọc bức tranh như một bậc thang.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại trục giữa", "Mình cùng quay lại thập giá và những người phía sau nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Một lỗ thủng trên tường", "Mình cùng nghĩ về ảo giác không gian nhé.", b("BRANCH_3B")),
   ("Từ ngôi mộ lên thập giá", "Mình cùng đọc tranh từ dưới lên nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một bài học. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một bài học về cái chết", "Ai rồi cũng chết, hãy sống sao cho xứng.", None),
   ("Một niềm tin", "Đức tin giúp con người vượt qua cái chết.", None),
   ("Một phát minh nghệ thuật", "Phép phối cảnh lần đầu tiên được dùng hoành tráng như vậy.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bộ xương và thập giá là những hình ảnh ai cũng hiểu.", None),
   ("Có lẽ khác", "Người có đức tin và người không có sẽ cảm nhận khác.", None),
   ("Họa sĩ sẽ thấy phối cảnh trước", "Một nhận xét tinh: mỗi người nhìn theo mối quan tâm riêng.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh được vẽ để người đứng trong nhà thờ tưởng như có một nhà nguyện thật khoét vào tường. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người bị đánh lừa", "Như mình thật sự tin có một không gian phía sau.", q("Q3B.2_A")),
   ("Người đứng ngay trước nhà nguyện", "Như chỉ cần bước lên là vào được.", q("Q3B.2_B")),
   ("Người đứng trước ngôi mộ", "Bộ xương ở ngay tầm mắt mình.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Bức tranh này được tính toán để đặt người xem vào một vị trí rất cụ thể."),
 "Q3B.2_A": Q("Bạn có thích những tác phẩm đánh lừa con mắt không?", [
   ("Có, rất thú vị", "Bị đánh lừa rồi nhận ra là một niềm vui.", None),
   ("Không, mình thích sự thật", "Với bạn, nghệ thuật nên thành thật.", None),
   ("Tùy mục đích", "Đánh lừa để giúp người ta cảm nhận thì đáng giá.", None),
 ], fb="Ảo giác ở đây không chỉ để chơi, mà để đưa người xem vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn bước lên được vào nhà nguyện ấy, bạn nghĩ mình sẽ đứng ở đâu?", [
   ("Cạnh hai người quỳ", "Cùng cầu nguyện với họ.", None),
   ("Dưới trần vòm", "Để ngước nhìn những ô vuông.", None),
   ("Mình không dám bước vào", "Một không gian thiêng liêng như vậy khiến mình e ngại.", None),
 ], fb="Tưởng tượng bước vào tranh là cách hiểu không gian được dựng cho ai.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bộ xương ở ngay tầm mắt, như đang nhìn bạn. Bạn cảm thấy thế nào?", [
   ("Bị nhắc nhở", "Như bộ xương đang nói với chính mình.", None),
   ("Muốn ngước lên", "Như muốn tránh nhìn cái chết, tìm điều khác ở trên.", None),
   ("Bình thản", "Một sự thật mà ai cũng biết.", None),
 ], fb="Đặt cái chết ngang tầm mắt là cách không để người xem né tránh.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về tầm mắt", "C3")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người phụ nữ chỉ tay có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn lên", "Một lời mời hướng mắt lên thập giá.", None),
   ("Hãy nhớ điều này", "Một lời nhắc về điều đang diễn ra.", None),
   ("Mình không đoán được", "Một gương mặt nghiêm như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh được treo trong bảo tàng, ở một bức tường trắng, không còn bàn thờ và nhà thờ quanh nó. Trải nghiệm sẽ thay đổi thế nào?", [
   ("Mất đi ảo giác", "Không còn không gian nhà thờ, cái lỗ trên tường bớt thật.", None),
   ("Dễ ngắm hơn", "Có thể đứng gần nhìn kỹ từng chi tiết.", None),
   ("Mất đi ý nghĩa", "Bức tranh được làm cho nơi cầu nguyện, không phải nơi trưng bày.", None),
 ], fb="Tưởng tượng một nơi khác giúp thấy nơi gốc quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Nếu đọc bức tranh từ dưới lên: bộ xương, người quỳ, người đứng, thập giá, Chúa Cha. Bạn thấy đó là một hành trình gì?", [
   ("Từ cái chết tới sự sống", "Từ bộ xương lên tới lời hứa cứu rỗi.", q("Q3C.2_A")),
   ("Từ con người tới thiêng liêng", "Từ người thường lên tới các vị thánh.", q("Q3C.2_B")),
   ("Từ thấp tới cao", "Như một bậc thang của thế giới.", q("Q3C.2_C")),
 ], fb="Đọc tranh theo chiều dọc biến bức tường thành một con đường."),
 "Q3C.2_A": Q("Nhớ lại một khoảnh khắc bạn nghĩ về cái chết rồi lại nghĩ về điều khiến mình hy vọng, cảm giác ấy có giống hành trình trong tranh không?", [
   ("Có, rất giống", "Đi từ nỗi sợ tới niềm tin là trải nghiệm của nhiều người.", None),
   ("Có, nhưng không theo trật tự như vậy", "Ngoài đời, cảm xúc thường lẫn lộn hơn.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Hai người quỳ ở bậc thấp, các vị thánh ở bậc cao. Bạn thấy người xem đứng ở bậc nào?", [
   ("Thấp hơn cả người quỳ", "Người xem ở dưới cùng, ngang với ngôi mộ.", None),
   ("Ngang với người quỳ", "Người xem như cũng đang quỳ cầu nguyện.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Vị trí của người xem trong hành trình dọc là một câu hỏi thú vị.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Một bậc thang từ thấp tới cao, như một trật tự của thế giới. Bạn thấy trật tự ấy chặt chẽ như thế nào?", [
   ("Như một bài toán", "Mọi thứ đều có vị trí chính xác.", None),
   ("Như một bài giảng", "Mỗi bậc là một bài học.", None),
   ("Quá cứng nhắc", "Với bạn, trật tự ấy hơi thiếu cảm xúc.", None),
 ], fb="Có người so bức tranh này với một phép chứng minh toán học.", d=q("Q3C.6"),
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì", "C10")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một hành trình từ dưới lên. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Khi các tầng nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó bớt đáng sợ", "Bộ xương giờ chỉ là bậc đầu của một hành trình.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại bộ xương", "Mình cùng quay lại phần dưới cùng nhé.", b("BRANCH_2D")),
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
   ("Thật đáng tiếc", "Nếu sống lâu hơn, ông còn làm được bao điều.", S4),
   ("Thật phi thường", "Chỉ một đời ngắn mà thay đổi cả hội họa.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết người vẽ giúp mình trân trọng bức tranh hơn."),
 "Q3D.2_B": Q("Đọc về phép phối cảnh xong, bạn có muốn tự kiểm tra lại trần vòm không?", [
   ("Có", "Mình cùng quay lại trần vòm kẻ ô nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Thấy tận mắt một điều vừa đọc làm mình nhớ nó lâu hơn."),
 "Q3D.2_C": Q("Hai người quỳ được vẽ to bằng các vị thánh, điều mới lạ thời ấy. Bạn thấy điều đó thế nào?", [
   ("Táo bạo", "Người thường đứng ngang với các vị thánh.", S4),
   ("Nhân văn", "Con người được coi trọng hơn, đúng tinh thần Phục Hưng.", S4),
   ("Mình muốn nhìn lại họ", "Mình cùng quay lại người đứng và người quỳ nhé.", b("BRANCH_2C")),
 ], fb="Tỉ lệ của nhân vật cũng là một tuyên bố về giá trị con người."),
 "Q3D.2_D": Q("'Ta đã từng là những gì các ngươi đang là, và những gì ta đang là, các ngươi rồi cũng sẽ là.' Bạn cảm thấy thế nào khi đọc câu ấy?", [
   ("Rùng mình", "Một câu nói thẳng thắn về cái chết.", None),
   ("Suy ngẫm", "Một lời nhắc sống sao cho có ý nghĩa.", None),
   ("Bình thản", "Một sự thật mà ai cũng biết.", None),
 ], fb="Một câu viết gần sáu trăm năm trước vẫn nói được với người hôm nay.", d=S4),
 "Q3D.2_E": Q("Dải trống giữa tranh từng có một bàn thờ thật, để thật và giả hòa vào nhau. Bạn thấy ý tưởng ấy thế nào?", [
   ("Rất khéo", "Một gờ đá thật làm kiến trúc vẽ càng như thật.", S4),
   ("Tiếc vì nay không còn", "Ngày nay ta không thấy được hiệu ứng trọn vẹn.", S4),
   ("Mình muốn nhìn lại dải trống", "Mình cùng quay lại phần dưới cùng nhé.", b("BRANCH_2D")),
 ], fb="Bức tranh từng là một phần của cả một không gian, không chỉ là hình trên tường."),
 "Q3D.2_F": Q("Bức tranh từng bị che hàng trăm năm, bị cắt đôi, rồi được ghép lại. Biết vậy, bạn nhìn bức tranh có khác không?", [
   ("Quý giá hơn", "Một bức tranh sống sót qua bao biến cố.", S4),
   ("Mình hiểu vì sao có chỗ phai màu", "Những vết sửa chữa giờ đã có lời giải thích.", S4),
   ("Không khác nhiều", "Với bạn, bức tranh vẫn là bức tranh.", S4),
 ], fb="Hành trình của một bức tranh cũng là một phần câu chuyện của nó."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt bộ xương", "Nhìn từ đó, mọi người phía trên rồi cũng sẽ như mình.", None),
   ("Qua mắt người quỳ", "Nhìn từ đó, phía trên là điều mình cầu xin.", None),
   ("Qua mắt Chúa Cha", "Nhìn từ đó, tất cả đều ở dưới tay mình.", None),
   ("Qua mắt người họa sĩ", "Nhìn từ đó, đây là một thử thách về phối cảnh.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một bức tranh khác.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Dựa vào những gì nhìn thấy là cách hiểu có điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Cảm xúc riêng cũng là một nguồn hiểu tranh rất thật.", None),
   ("Thông tin mình đã đọc", "Thông tin giúp mình nhìn rõ hơn những gì có trên tranh.", None),
   ("Kết hợp tất cả", "Kết hợp nhiều nguồn thường cho một cách hiểu vững nhất.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Trục thiêng liêng ở giữa là trái tim của bức tranh, và bạn đã dừng lại đúng chỗ ấy.",
  "Trần vòm kẻ ô là phát minh lớn nhất của bức tranh, bạn đã nhìn nó thật kỹ.",
  "Người đứng và người quỳ là cầu nối với người xem, bạn đã thấy.",
  "Bộ xương dưới cùng là lời nhắc mà nhiều người muốn né tránh, còn bạn thì không.",
  "Bạn nhớ cách bức tường được biến thành một không gian, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
