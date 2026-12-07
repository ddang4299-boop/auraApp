"""Kịch bản Socratic: Bàn thờ Ghent (Jan van Eyck và Hubert van Eyck).
Chạy: python content/paintings/ghent-altarpiece/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Ghent Altarpiece"
BRIEF = {
 "title_vi": "Bàn thờ Ghent", "artist_vi": "Jan van Eyck", "painting_type": "figure",
 "figure_terms": "Con Chiên, Đấng ngự trên ngai, thiên thần hát và các thẩm phán cưỡi ngựa",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Con Chiên trên bàn thờ", "short": "Con Chiên",
   "keywords": ["con chiên", "bàn thờ", "chim bồ câu", "đài phun nước", "tia sáng", "đồng cỏ"]},
  {"id": "BRANCH_2B", "title": "Đấng ngự trên ngai", "short": "Ngai vàng",
   "keywords": ["ngai", "áo đỏ", "mũ ba tầng", "đức mẹ", "gioan tẩy giả", "ban phép lành"]},
  {"id": "BRANCH_2C", "title": "Thiên thần hát", "short": "Thiên thần",
   "keywords": ["thiên thần", "hát", "giá nhạc", "không có cánh", "miệng há", "giọng"]},
  {"id": "BRANCH_2D", "title": "Các thẩm phán công chính", "short": "Thẩm phán",
   "keywords": ["thẩm phán", "cưỡi ngựa", "bị đánh cắp", "bản chép", "hiệp sĩ", "mất tích"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự trang nghiêm, rực rỡ và yên tĩnh của một ngày lễ"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng trong nhà nguyện, trước bàn thờ mở ra vào ngày lễ"},
                 "BRANCH_3C": {"title": "Trời và đất", "focus": "vẻ đẹp của thế giới trần gian đặt cạnh những hình ảnh thiêng liêng"}},
 "facts": [
  {"code": "C1", "topic": "Bàn thờ: ai vẽ, khi nào, ở đâu", "source": W,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "van eyck", "hubert", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bàn thờ ở đâu, lớn cỡ nào",
   "content": "Theo một dòng chữ trên khung (nay đã mất), Hubert van Eyck, 'không ai lớn hơn', bắt đầu bàn thờ, và người em Jan van Eyck, tự nhận là 'thứ hai trong nghề', hoàn thành năm 1432. Các nhà nghiên cứu cho rằng Hubert lên thiết kế, còn Jan vẽ phần lớn các tấm; Hubert mất năm 1426. Bàn thờ sơn dầu trên gỗ sồi, khi mở rộng khoảng 350 × 461 cm, gồm 12 tấm, tám tấm vẽ cả mặt sau. Nó vẫn ở chỗ cũ: Nhà thờ chính tòa Thánh Bavo, Ghent."},
  {"code": "C2", "topic": "Người đặt vẽ và ngày khánh thành", "source": W,
   "keywords": ["người đặt vẽ", "joos vijd", "lysbette borluut", "nhà nguyện", "khánh thành", "mặt ngoài"],
   "trigger_condition": "Hỏi ai đặt vẽ, vẽ để làm gì, mặt ngoài vẽ gì",
   "content": "Thương gia giàu có Joos Vijd, một người có thế lực ở Ghent, và vợ là Lysbette Borluut đặt vẽ bàn thờ cho nhà nguyện của gia đình trong nhà thờ Thánh Gioan Tẩy Giả (nay là nhà thờ Thánh Bavo). Hai ông bà không có con; bàn thờ là cách để lại tên tuổi. Khi đóng lại, mặt ngoài vẽ cảnh Truyền tin, chân dung hai ông bà quỳ, và hai tượng thánh vẽ giả đá màu xám. Bàn thờ được khánh thành ngày 6/5/1432."},
  {"code": "C3", "topic": "Con Chiên, chim bồ câu và đài phun nước", "source": W,
   "keywords": ["con chiên", "bồ câu", "đài phun nước", "chén vàng", "trục thẳng đứng", "thiên thần quỳ"],
   "trigger_condition": "Hỏi Con Chiên là gì, tấm giữa dưới vẽ gì",
   "content": "Tấm lớn giữa tầng dưới (134,3 × 237,5 cm) vẽ Con Chiên của Thiên Chúa, biểu tượng của Chúa Kitô, đứng trên bàn thờ giữa đồng cỏ, 14 thiên thần quây quanh. Máu từ ngực Con Chiên chảy vào chén vàng, nhưng Con Chiên không lộ vẻ đau đớn. Chim bồ câu là Chúa Thánh Thần, tỏa tia sáng vàng. Đấng trên ngai ở tầng trên, chim bồ câu, Con Chiên và đài phun nước 'nguồn nước sự sống' nằm trên cùng một trục thẳng đứng."},
  {"code": "C4", "topic": "Đấng ngự trên ngai, Đức Mẹ và Thánh Gioan", "source": W, "certainty": "contested",
   "keywords": ["đấng ngự trên ngai", "chúa cha", "chúa kitô", "đức mẹ", "gioan tẩy giả", "bồ nông"],
   "trigger_condition": "Hỏi nhân vật áo đỏ ở giữa là ai",
   "content": "Tầng trên có ba nhân vật lớn ngự trên ngai: Đức Mẹ đọc sách bên trái, Thánh Gioan Tẩy Giả bên phải, và ở giữa là một nhân vật mà các nhà sử học nghệ thuật vẫn tranh cãi: Chúa Cha, Chúa Kitô, hay cả Ba Ngôi trong một người. Ngài nhìn thẳng ra người xem, giơ tay ban phép lành; dưới chân là một vương miện. Tấm gấm vàng sau ngai thêu hình chim bồ nông: thời ấy người ta tin bồ nông lấy máu mình nuôi con, một ẩn dụ về sự hy sinh."},
  {"code": "C5", "topic": "Thiên thần hát và chơi nhạc", "source": W,
   "keywords": ["thiên thần", "không có cánh", "giọng nữ cao", "giọng trầm", "đàn ống", "miệng há"],
   "trigger_condition": "Hỏi vì sao thiên thần không có cánh, thiên thần đang làm gì",
   "content": "Hai tấm thiên thần (mỗi tấm 161 × 69,3 cm) ở hai bên ba nhân vật trên ngai. Khác với thói quen thời ấy, các thiên thần không có cánh, gương mặt không lý tưởng hóa mà mỗi người một vẻ; họ mặc áo lễ như trong một thánh lễ. Bên trái, tám thiên thần hát trước giá nhạc, miệng, lưỡi, răng được vẽ kỹ đến mức nhà nghiên cứu Elisabeth Dhanens nói có thể nhận ra ai hát giọng nữ cao, ai giọng trầm. Bên phải, một thiên thần chơi đàn ống vẽ chính xác đến mức người ta đã làm lại được một cây đàn chơi được."},
  {"code": "C6", "topic": "Adam và Eva", "source": W,
   "keywords": ["adam", "eva", "hốc tường", "joseph ii", "bản sao mặc áo", "bước ra khỏi khung"],
   "trigger_condition": "Hỏi về Adam và Eva ở hai đầu",
   "content": "Ở hai đầu tầng trên, Adam và Eva gần bằng người thật đứng trong hai hốc tường, mắt nhìn xuống, vẻ buồn bã: một trong những hình người khỏa thân sớm và thẳng thắn nhất của hội họa phương Tây. Bàn chân Adam như bước ra khỏi hốc tường, vào không gian của người xem. Năm 1781, Hoàng đế Joseph II thấy hai tấm này khó chấp nhận, đòi gỡ xuống; thế kỷ 19, chúng bị thay bằng bản sao vẽ thêm áo, bản sao ấy nay vẫn còn trong nhà thờ."},
  {"code": "C7", "topic": "Các thẩm phán công chính và vụ trộm", "source": W, "certainty": "contested",
   "keywords": ["thẩm phán công chính", "bị đánh cắp", "năm 1934", "bản chép", "van der veken", "chân dung hai anh em"],
   "trigger_condition": "Hỏi tấm tranh nào bị đánh cắp",
   "content": "Tấm ngoài cùng bên trái tầng dưới là 'Các thẩm phán công chính'. Năm 1934, tấm này và tấm Thánh Gioan Tẩy Giả bị đánh cắp; kẻ trộm trả lại tấm Thánh Gioan, còn tấm Thẩm phán đến nay vẫn mất tích. Tấm ta thấy hôm nay là bản chép của họa sĩ phục chế Jef Van der Veken. Có giả thuyết rằng người cưỡi ngựa thứ ba và thứ tư là chân dung của chính Jan và Hubert van Eyck."},
  {"code": "C8", "topic": "Ánh sáng và sơn dầu", "source": W,
   "keywords": ["ánh sáng", "sơn dầu", "lớp màu trong", "phản chiếu", "phối cảnh không khí", "cây cỏ"],
   "trigger_condition": "Hỏi kỹ thuật vẽ, vì sao màu và ánh sáng đẹp",
   "content": "Có người gọi đây là 'bức tranh sơn dầu lớn đầu tiên'. Nhờ cách dùng sơn dầu và những lớp màu trong suốt, Van Eyck tạo được hiệu ứng ánh sáng tinh tế: bóng đổ chéo ngắn cho thấy nguồn sáng nằm ngoài tranh, từ chính nhà nguyện. Ánh sáng phản chiếu trên áo giáp, trên mặt nước, trên ống đàn. Cây cỏ được vẽ chính xác như sách thực vật học, và núi phía xa là ví dụ đầu tiên được biết về phối cảnh không khí: càng xa càng mờ xanh."},
  {"code": "C9", "topic": "Hành trình lưu lạc", "source": W,
   "keywords": ["lưu lạc", "napoléon", "berlin", "mỏ muối", "đức quốc xã", "monuments"],
   "trigger_condition": "Hỏi bàn thờ đã trải qua những gì, bị mang đi đâu",
   "content": "Bàn thờ trải qua 13 vụ phạm pháp, trong đó bảy lần bị trộm. Sau Cách mạng Pháp, nó bị đưa sang trưng bày ở Louvre, Paris, rồi về Ghent năm 1815. Một số cánh bị cầm cố rồi bán, cuối cùng về tay vua Phổ ở Berlin; năm 1920 Đức phải trả lại theo Hòa ước Versailles. Năm 1942, Hitler ra lệnh chiếm bàn thờ; nó bị cất trong mỏ muối Altaussee, làm hỏng nặng lớp sơn. Năm 1945, nhóm 'Monuments Men' của quân Đồng minh tìm lại và trao trả cho Bỉ."},
  {"code": "C10", "topic": "Trùng tu và gương mặt Con Chiên", "source": W,
   "keywords": ["trùng tu", "gương mặt con chiên", "sơn đè", "năm 2020", "kik-irpa", "sau kính"],
   "trigger_condition": "Hỏi về lần trùng tu, vì sao Con Chiên có mặt giống người",
   "content": "Từ tháng 10/2012, Viện Di sản Văn hóa Hoàng gia Bỉ (KIK-IRPA) trùng tu bàn thờ với ngân sách 2,2 triệu euro; khách có thể xem thợ làm việc qua tấm kính ở Bảo tàng Mỹ thuật Ghent. Khoảng 70% bề mặt các tấm mặt ngoài từng bị vẽ đè ở thế kỷ 16. Năm tấm dưới xong vào tháng 1/2020; thay đổi gây chú ý nhất là gương mặt gốc của Con Chiên: rất giống người, đôi mắt hướng thẳng ra phía trước, như nhìn người xem."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Con Chiên trên bàn thờ là gì?",
                     "Tấm tranh nào bị đánh cắp?", "Vì sao thiên thần không có cánh?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bàn thờ một lượt: tầng trên có những nhân vật lớn ngự trên ngai, tầng dưới là đồng cỏ xanh với Con Chiên ở giữa và đoàn người kéo về. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm.", q("Q1.1_A")),
   ("Rực rỡ", "Bạn thấy sự rực rỡ của màu sắc.", q("Q1.1_B")),
   ("Đông đúc", "Bạn thấy đông người, nhiều chi tiết.", q("Q1.1_C")),
   ("Yên bình", "Bạn thấy sự yên bình.", q("Q1.1_D")),
   ("Choáng ngợp", "Bạn thấy choáng ngợp vì kích thước.", q("Q1.1_E")),
   ("Tò mò", "Bạn tò mò về những biểu tượng.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự trang nghiêm ấy đến từ đâu, theo bạn?", [
   ("Nhân vật áo đỏ", "Bạn thấy nó ở nhân vật áo đỏ trên ngai.", b("BRANCH_2B")),
   ("Con Chiên trên bàn thờ", "Bạn thấy nó ở Con Chiên trên bàn thờ.", b("BRANCH_2A")),
   ("Hàng lối ngay ngắn", "Bạn thấy nó ở các tấm xếp hàng ngay ngắn.", b("BRANCH_2E"), CL),
   ("Đoàn người kéo về", "Bạn thấy nó ở đoàn người kéo về từ bốn phía.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm hiểu sự trang nghiêm ấy nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Màu nào rực rỡ nhất với bạn?", [
   ("Đỏ của áo choàng", "Bạn thấy màu đỏ của áo choàng giữa tầng trên.", b("BRANCH_2B")),
   ("Xanh của đồng cỏ", "Bạn thấy màu xanh của đồng cỏ.", b("BRANCH_2A")),
   ("Gấm vàng của thiên thần", "Bạn thấy màu gấm vàng của áo thiên thần.", b("BRANCH_2C")),
   ("Sắc màu cả bàn thờ", "Bạn thấy cả bàn thờ cùng rực lên.", b("BRANCH_2E"), CL),
 ], fb="Màu sắc ở đây được tạo nên bằng sơn dầu, lớp nọ chồng lớp kia.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự đông đúc ấy rõ nhất ở đâu, theo bạn?", [
   ("Quanh bàn thờ", "Bạn thấy nó quanh bàn thờ Con Chiên.", b("BRANCH_2A")),
   ("Đoàn người cưỡi ngựa", "Bạn thấy nó ở đoàn người cưỡi ngựa bên trái.", b("BRANCH_2D")),
   ("Nhóm thiên thần", "Bạn thấy nó ở nhóm thiên thần chen nhau.", b("BRANCH_2C")),
   ("Khắp hai tầng", "Bạn thấy nó khắp hai tầng tranh.", b("BRANCH_2E"), CL),
 ], fb="Bàn thờ có tới hàng trăm nhân vật.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự yên bình ấy đến từ đâu, theo bạn?", [
   ("Đồng cỏ xanh", "Bạn thấy nó ở đồng cỏ xanh tầng dưới.", b("BRANCH_2A")),
   ("Gương mặt Đức Mẹ", "Bạn thấy nó ở Đức Mẹ đang đọc sách.", b("BRANCH_2B")),
   ("Ánh sáng dịu", "Bạn thấy nó ở ánh sáng dịu khắp tranh.", b("BRANCH_2E"), CL),
   ("Đoàn người chậm rãi", "Bạn thấy nó ở những người đi chậm rãi.", b("BRANCH_2D")),
 ], fb="Mình cùng nhìn sự yên bình ấy gần hơn nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Điều gì làm bạn choáng ngợp nhất?", [
   ("Kích thước", "Bạn choáng ngợp vì bàn thờ to lớn.", b("BRANCH_2E"), CL),
   ("Nhân vật ngự trên ngai", "Bạn choáng ngợp vì nhân vật ngự trên ngai.", b("BRANCH_2B")),
   ("Từng chi tiết nhỏ", "Bạn choáng ngợp vì chi tiết nhỏ nào cũng kỹ.", b("BRANCH_2C")),
   ("Con Chiên giữa trung tâm", "Bạn choáng ngợp vì mọi thứ đều hướng về Con Chiên.", b("BRANCH_2A")),
 ], fb="Bàn thờ khi mở rộng to hơn cả một bức tường nhỏ.", condition="Q1 == E"),
 "Q1.1_F": Q("Bạn tò mò về biểu tượng nào trước?", [
   ("Con Chiên", "Bạn tò mò về Con Chiên trên bàn thờ.", b("BRANCH_2A")),
   ("Mũ ba tầng", "Bạn tò mò về chiếc mũ ba tầng nạm ngọc.", b("BRANCH_2B")),
   ("Không có cánh", "Bạn tò mò vì sao thiên thần không có cánh.", b("BRANCH_2C")),
   ("Người cưỡi ngựa", "Bạn tò mò về những người cưỡi ngựa.", b("BRANCH_2D")),
 ], fb="Bàn thờ này đầy biểu tượng, mình cùng bắt đầu nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Con Chiên", "Bạn chọn Con Chiên, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Ngai vàng", "Bạn chọn nhân vật trên ngai, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Thiên thần", "Bạn chọn nhóm thiên thần hát, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Thẩm phán", "Bạn chọn những người cưỡi ngựa, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả bàn thờ và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn tấm lớn giữa tầng dưới nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Con Chiên trắng", "Bạn để ý Con Chiên trắng trên bàn thờ.", q("Q2A.2_A")),
   ("Bàn thờ đỏ", "Bạn để ý bàn thờ phủ vải đỏ.", q("Q2A.2_A")),
   ("Tia sáng từ trên cao", "Bạn để ý những tia sáng từ trên cao.", q("Q2A.2_B")),
   ("Đài phun nước", "Bạn để ý đài phun nước phía trước.", q("Q2A.2_C")),
 ], fb="Mọi thứ ở tầng dưới đều hướng về Con Chiên."),
 "Q2A.2_A": Q("Mình đã phóng to bàn thờ rồi đó: một Con Chiên trắng đứng trên bàn thờ phủ vải đỏ, quanh là các thiên thần cánh nhiều màu quỳ gối; phía trên, chim bồ câu tỏa những tia sáng vàng mảnh xuống đồng cỏ. Bạn thấy Con Chiên ấy thế nào?", [
   ("Hiền lành", "Bạn thấy hiền lành.", None),
   ("Thiêng liêng", "Bạn thấy thiêng liêng.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn gương mặt Con Chiên nhé.", None),
 ], fb="Con Chiên là biểu tượng của Chúa Kitô.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi Con Chiên là gì", "C3")),
 "Q2A.3_A": Q("Từ ngực Con Chiên, một dòng máu chảy vào chén vàng, nhưng Con Chiên vẫn đứng yên, không lộ vẻ đau. Bạn thấy chi tiết ấy gợi gì?", [
   ("Sự hy sinh", "Bạn thấy sự hy sinh.", None),
   ("Sự bình thản", "Bạn thấy sự bình thản.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm ở phần sau nhé.", None),
 ], fb="Con Chiên không đau đớn: một cách nói về sự hy sinh của Chúa Kitô.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Gương mặt Con Chiên hướng thẳng ra phía trước. Nếu nó đang nhìn bạn, bạn cảm thấy thế nào?", [
   ("Được chú ý", "Bạn thấy mình được chú ý.", None),
   ("Hơi bối rối", "Bạn thấy hơi bối rối.", None),
   ("Bình yên", "Bạn thấy bình yên.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn thẳng vào mắt nó nhé.", None),
 ], fb="Gương mặt ấy là điều mới được phát hiện khi trùng tu.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi vì sao Con Chiên có mặt giống người", "C10")),
 "Q2A.2_B": Q("Chim bồ câu bay thấp trên bầu trời, quanh là những vòng sáng trắng vàng, tỏa tia mảnh xuống đồng cỏ. Bạn thấy ánh sáng ấy khác ánh nắng thường thế nào?", [
   ("Không có bóng", "Bạn thấy nó không đổ bóng.", None),
   ("Như phép màu", "Bạn thấy nó như phép màu.", None),
   ("Mình chưa thấy khác", "Chưa thấy cũng không sao, bạn thử tìm bóng đổ dưới chân các thánh nhé.", None),
 ], fb="Ánh sáng thiêng không đổ bóng, như thành Giêrusalem mới không cần mặt trời.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Chim bồ câu, Con Chiên và đài phun nước nằm thẳng một hàng từ trên xuống. Bạn nghĩ vì sao họa sĩ xếp như vậy?", [
   ("Để nối trời với đất", "Bạn nghĩ để nối trời với đất.", None),
   ("Để mắt đi theo", "Bạn nghĩ để mắt người xem đi theo.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn từ trên xuống dưới giữa tranh nhé.", None),
 ], fb="Trục ấy còn nối lên tới nhân vật trên ngai ở tầng trên.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi tấm giữa dưới vẽ gì", "C3")),
 "Q2A.2_C": Q("Ở phía trước, một đài phun nước tám cạnh, nước chảy thành dòng nhỏ về phía người xem. Bạn thấy đài nước ấy thế nào?", [
   ("Mát lành", "Bạn thấy mát lành.", None),
   ("Như trung tâm của vườn", "Bạn thấy như trung tâm của khu vườn.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía dưới bàn thờ nhé.", None),
 ], fb="Đài phun nước được gọi là 'nguồn nước sự sống'.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Dòng nước từ đài phun chảy về phía người xem, như đi ra khỏi tranh. Bạn thấy chi tiết ấy mời gọi điều gì?", [
   ("Mời người xem bước vào", "Bạn thấy nó mời người xem bước vào.", None),
   ("Chia sẻ sự sống", "Bạn thấy nó như chia sẻ sự sống.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cứ để dòng nước ấy chảy trong trí mình.", None),
 ], fb="Dòng chữ trên thành đài nói đây là nguồn nước chảy ra từ ngai Thiên Chúa và Con Chiên.", d=b("BRANCH_3B")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn giữa tầng trên nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Áo choàng đỏ", "Bạn để ý tấm áo choàng đỏ thẫm.", q("Q2B.2_A")),
   ("Mũ ba tầng", "Bạn để ý chiếc mũ ba tầng nạm ngọc.", q("Q2B.2_A")),
   ("Đức Mẹ đọc sách", "Bạn để ý Đức Mẹ áo xanh đang đọc sách.", q("Q2B.2_B")),
   ("Vương miện dưới chân", "Bạn để ý vương miện đặt dưới chân.", q("Q2B.2_C")),
 ], fb="Ba nhân vật lớn ngự trên ngai ở chính giữa tầng trên."),
 "Q2B.2_A": Q("Mình đã phóng to ngai vàng rồi đó: một nhân vật râu đen, áo choàng đỏ thẫm, đội mũ ba tầng nạm ngọc trai, tay phải giơ lên ban phép lành, tay trái cầm vương trượng; sau lưng là tấm gấm vàng có chữ. Bạn thấy nhân vật ấy thế nào?", [
   ("Uy nghi", "Bạn thấy uy nghi.", None),
   ("Hiền từ", "Bạn thấy hiền từ.", None),
   ("Xa cách", "Bạn thấy xa cách.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ánh mắt của ngài nhé.", None),
 ], fb="Ngài nhìn thẳng ra người xem.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi nhân vật áo đỏ ở giữa là ai", "C4")),
 "Q2B.3_A": Q("Người ta vẫn chưa thống nhất nhân vật này là Chúa Cha, Chúa Kitô, hay cả ba ngôi trong một người. Bạn nghĩ vì sao họa sĩ để điều đó mơ hồ?", [
   ("Để người xem tự nghĩ", "Bạn nghĩ để người xem tự nghĩ.", None),
   ("Vì thời ấy ai cũng biết", "Bạn nghĩ vì người thời ấy đã biết rõ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, các nhà nghiên cứu cũng vậy.", None),
 ], fb="Câu hỏi này vẫn được tranh luận.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn đứng trong nhà nguyện, ngước lên gặp ánh mắt của nhân vật ấy, bạn sẽ làm gì?", [
   ("Cúi đầu", "Bạn sẽ cúi đầu.", None),
   ("Nhìn lại", "Bạn sẽ nhìn lại.", None),
   ("Đứng lặng", "Bạn sẽ đứng lặng.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào nhà nguyện là cách cảm được bàn thờ như người thời ấy.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bên trái, Đức Mẹ áo xanh đội vương miện hoa và sao, cúi đọc một cuốn sách bọc vải xanh. Bạn thấy Đức Mẹ ở đây thế nào?", [
   ("Dịu dàng", "Bạn thấy dịu dàng.", None),
   ("Chăm chú", "Bạn thấy chăm chú.", None),
   ("Như cô dâu", "Bạn thấy như một cô dâu.", None),
 ], fb="Đức Mẹ ăn mặc như một cô dâu, tay cầm sách như 'Tòa của Sự Khôn ngoan'.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Bên phải, Thánh Gioan Tẩy Giả cũng cầm sách, giơ tay, mắt hướng về nhân vật ở giữa. Bạn thấy hai người hai bên làm gì cho nhân vật ở giữa?", [
   ("Làm ngài nổi bật", "Bạn thấy họ làm ngài nổi bật.", None),
   ("Giới thiệu ngài", "Bạn thấy họ như giới thiệu ngài với người xem.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn ánh mắt Thánh Gioan nhé.", None),
 ], fb="Ba nhân vật trên ngai làm thành một nhóm cổ điển của nghệ thuật Kitô giáo.", d=b("BRANCH_3A")),
 "Q2B.2_C": Q("Dưới chân nhân vật áo đỏ là một chiếc vương miện chạm thủng, đặt trên bậc thềm. Bạn nghĩ vì sao vương miện lại ở dưới chân?", [
   ("Vì ngài vượt trên vua chúa", "Bạn nghĩ vì ngài vượt trên mọi vua chúa.", None),
   ("Để dâng lên", "Bạn nghĩ đó là vật được dâng lên.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Trên áo ngài có dòng chữ 'Vua các vua, Chúa các chúa'.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Tấm gấm vàng sau ngai thêu hình chim bồ nông; người xưa tin bồ nông lấy máu mình nuôi con. Bạn thấy chi tiết nhỏ ấy nối với Con Chiên ở dưới thế nào?", [
   ("Cùng nói về hy sinh", "Bạn thấy cả hai cùng nói về sự hy sinh.", None),
   ("Một lời nhắc", "Bạn thấy nó như một lời nhắc kín đáo.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn kỹ tấm gấm vàng nhé.", None),
 ], fb="Những biểu tượng nhỏ nối các tấm với nhau.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn tấm bên trái tầng trên nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Miệng đang hát", "Bạn để ý những cái miệng đang hát.", q("Q2C.2_A")),
   ("Áo gấm đỏ", "Bạn để ý những tấm áo gấm đỏ.", q("Q2C.2_A")),
   ("Không có cánh", "Bạn để ý thiên thần không có cánh.", q("Q2C.2_B")),
   ("Giá nhạc gỗ", "Bạn để ý giá nhạc gỗ chạm.", q("Q2C.2_C")),
 ], fb="Đây là một dàn hợp xướng thiên thần."),
 "Q2C.2_A": Q("Mình đã phóng to nhóm thiên thần rồi đó: tám thiên thần tóc vàng xoăn đội vương miện nhỏ, áo choàng gấm đỏ, chen nhau trước giá nhạc gỗ chạm; miệng há ra mỗi người một kiểu, mắt nhíu lại như đang lấy hơi. Bạn thấy họ thế nào?", [
   ("Say sưa", "Bạn thấy say sưa.", None),
   ("Rất thật", "Bạn thấy rất thật, như người.", None),
   ("Nghiêm túc", "Bạn thấy nghiêm túc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn từng cái miệng nhé.", None),
 ], fb="Van Eyck vẽ cả lưỡi, cả răng của từng thiên thần.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi thiên thần đang làm gì", "C5")),
 "Q2C.3_A": Q("Có nhà nghiên cứu nói nhìn miệng có thể đoán ai hát giọng cao, ai hát giọng trầm. Bạn thử đoán thiên thần nào hát giọng cao nhất?", [
   ("Người há miệng to", "Bạn đoán người há miệng to nhất.", None),
   ("Người nhíu mắt", "Bạn đoán người nhíu mắt nhất.", None),
   ("Không đoán được", "Không đoán được cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Mỗi gương mặt được vẽ theo một giọng hát khác nhau.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn nghe được bài hát của nhóm thiên thần ấy, bạn nghĩ nó vang lên thế nào?", [
   ("Trong trẻo", "Bạn nghe trong trẻo.", None),
   ("Vang vọng", "Bạn nghe vang vọng như trong nhà thờ.", None),
   ("Nhiều bè", "Bạn nghe nhiều bè hòa vào nhau.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Thiên thần ở đây không có cánh, gương mặt cũng không hoàn hảo mà mỗi người một vẻ. Bạn thấy họ giống thiên thần hay giống người?", [
   ("Giống người", "Bạn thấy giống người.", None),
   ("Giống thiên thần", "Bạn thấy vẫn giống thiên thần.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
 ], fb="Họ mặc áo lễ như những người hát trong thánh lễ thật.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi vì sao thiên thần không có cánh", "C5")),
 "Q2C.3_B": Q("Thiên thần giống người hát lễ thật đến mức người xem dễ tưởng đó là cảnh nhà thờ thời ấy. Bạn thấy điều đó làm thiên đường gần hay xa hơn?", [
   ("Gần hơn", "Bạn thấy thiên đường gần hơn.", None),
   ("Xa hơn", "Bạn thấy thiên đường xa hơn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, dòng chữ trên khung nhắc đây là trời cao.", None),
 ], fb="Trời và đất gần nhau trong cách vẽ của Van Eyck.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Các thiên thần đứng trước giá nhạc có bản nhạc, nhưng không ai nhìn vào bản nhạc. Bạn nghĩ vì sao?", [
   ("Họ thuộc lòng", "Bạn nghĩ họ đã thuộc lòng.", None),
   ("Họ hát bằng cảm xúc", "Bạn nghĩ họ hát bằng cảm xúc.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn hướng mắt của họ nhé.", None),
 ], fb="Mỗi gương mặt nhìn một hướng khác nhau.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Các thiên thần đứng cao thấp như một con sóng, mỗi người nhìn một hướng. Bạn thấy cách xếp ấy tạo cảm giác gì?", [
   ("Sống động", "Bạn thấy sống động.", None),
   ("Như đang chuyển động", "Bạn thấy như đang chuyển động.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn đỉnh đầu các thiên thần nhé.", None),
 ], fb="Miệng mở và đầu nghiêng làm nhóm người như đang thở.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn tấm ngoài cùng bên trái tầng dưới nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ngựa trắng", "Bạn để ý con ngựa trắng phía trước.", q("Q2D.2_A")),
   ("Mũ lông", "Bạn để ý những chiếc mũ lông, mũ vải.", q("Q2D.2_A")),
   ("Áo choàng xanh", "Bạn để ý người mặc áo choàng xanh.", q("Q2D.2_B")),
   ("Đồi đá phía sau", "Bạn để ý đồi đá và tháp phía sau.", q("Q2D.2_C")),
 ], fb="Đây là đoàn 'Các thẩm phán công chính'."),
 "Q2D.2_A": Q("Mình đã phóng to đoàn người rồi đó: những người đàn ông mặc áo choàng xanh, đỏ, đội mũ lông, cưỡi ngựa trắng và nâu tiến về phía bên phải; phía sau là đồi đá và tháp nhà thờ xa xa. Bạn thấy họ thế nào?", [
   ("Đường hoàng", "Bạn thấy đường hoàng.", None),
   ("Thong thả", "Bạn thấy thong thả.", None),
   ("Giàu có", "Bạn thấy giàu có.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hướng họ đi nhé.", None),
 ], fb="Họ đang đi về phía Con Chiên ở tấm giữa.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Tấm bạn đang nhìn thật ra là một bản chép: tấm gốc đã bị đánh cắp và chưa bao giờ được tìm thấy. Biết vậy, bạn nhìn nó khác đi không?", [
   ("Thấy tiếc", "Bạn thấy tiếc.", None),
   ("Thấy tò mò", "Bạn thấy tò mò về tấm gốc.", None),
   ("Không khác lắm", "Bạn thấy bản chép vẫn đủ đẹp.", None),
 ], fb="Bản chép do một họa sĩ phục chế người Bỉ vẽ.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi tấm tranh nào bị đánh cắp", "C7")),
 "Q2D.4_A": Q("Nếu bạn là người tìm thấy tấm tranh mất tích ấy, bạn sẽ làm gì đầu tiên?", [
   ("Báo cho nhà thờ", "Bạn sẽ báo cho nhà thờ.", None),
   ("Đặt nó cạnh bản chép", "Bạn sẽ đặt nó cạnh bản chép để so.", None),
   ("Ngắm thật lâu", "Bạn sẽ ngắm nó thật lâu.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Tấm tranh mất tích vẫn là một bí ẩn của nghệ thuật.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Có giả thuyết: hai người cưỡi ngựa trong đoàn là chân dung của chính hai anh em họa sĩ. Bạn thấy họa sĩ tự vẽ mình vào đoàn người có ý gì?", [
   ("Như một chữ ký", "Bạn thấy như một chữ ký.", None),
   ("Để cùng đi tới Con Chiên", "Bạn thấy họ muốn cùng đi tới Con Chiên.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây chỉ là một giả thuyết.", None),
 ], fb="Một trong hai gương mặt giống bức chân dung được cho là tự họa của Jan van Eyck.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Các thẩm phán không phải là thánh, vậy mà cũng có mặt. Bạn nghĩ vì sao?", [
   ("Vì người đặt vẽ là quan chức", "Bạn nghĩ vì người đặt vẽ là một quan chức thành phố.", None),
   ("Vì công lý cũng đáng quý", "Bạn nghĩ vì sự công bằng cũng được tôn vinh.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là một câu hỏi lâu nay.", None),
 ], fb="Có lẽ các thẩm phán gợi tới vai trò của người đặt vẽ trong hội đồng thành phố.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi ai đặt vẽ", "C2")),
 "Q2D.2_C": Q("Phía sau đoàn người là đồi đá, cây cối và một tòa tháp xa, vẽ kỹ từng tảng đá. Bạn thấy phong cảnh ấy thế nào?", [
   ("Như thật", "Bạn thấy như thật.", None),
   ("Như mơ", "Bạn thấy như mơ.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn nửa trên của tấm nhé.", None),
 ], fb="Phong cảnh liền mạch chạy qua cả năm tấm dưới.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Núi càng xa càng mờ xanh, như có không khí ở giữa. Bạn thấy cách vẽ ấy làm gì cho phong cảnh?", [
   ("Làm nó sâu hơn", "Bạn thấy nó làm phong cảnh sâu hơn.", None),
   ("Làm nó thật hơn", "Bạn thấy nó làm phong cảnh thật hơn.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử so núi gần và núi xa nhé.", None),
 ], fb="Đây được xem là ví dụ đầu tiên được biết về phối cảnh không khí.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi kỹ thuật vẽ", "C8")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả bàn thờ nhé. Bạn thấy hai tầng khác nhau thế nào?", [
   ("Tầng trên là trời", "Bạn thấy tầng trên là trời.", None),
   ("Tầng dưới là đất", "Bạn thấy tầng dưới như mặt đất.", None),
   ("Tầng trên tách rời", "Bạn thấy tầng trên chia ô, tầng dưới liền mạch.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn đường viền giữa các tấm nhé.", None),
 ], fb="Tầng dưới là một phong cảnh liền qua năm tấm.", d=q("Q2E.2")),
 "Q2E.2": Q("Bàn thờ thường đóng lại; mặt ngoài vẽ giản dị, chỉ mở ra vào ngày lễ. Bạn thấy lúc mở ra, người xem sẽ cảm thấy gì?", [
   ("Ngỡ ngàng", "Bạn thấy họ sẽ ngỡ ngàng.", None),
   ("Như mở cửa trời", "Bạn thấy như mở cửa trời.", None),
   ("Háo hức", "Bạn thấy họ sẽ háo hức.", None),
 ], fb="Mặt ngoài giản dị làm mặt trong càng rực rỡ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi mặt ngoài vẽ gì", "C2")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tưởng tượng bỏ tầng trên đi, chỉ còn tầng dưới. Bạn thấy bàn thờ sẽ mất đi điều gì?", [
   ("Mất đi trục chính", "Bạn thấy nó mất đi trục từ trên xuống.", None),
   ("Mất đi sự uy nghi", "Bạn thấy nó mất đi sự uy nghi.", None),
   ("Mất đi âm nhạc", "Bạn thấy nó mất đi tiếng hát thiên thần.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả hai tầng nhé.", None),
 ], fb="Hai tầng nối với nhau qua một trục thẳng đứng ở giữa.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Quanh chim bồ câu", "Bạn thấy quanh chim bồ câu sáng nhất.", q("Q2E.3_A")),
   ("Trên ngai vàng", "Bạn thấy ngai vàng sáng nhất.", q("Q2E.3_B")),
   ("Trên đồng cỏ", "Bạn thấy đồng cỏ sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng ở đây vừa tự nhiên vừa thiêng liêng.", _light_entry=True),
 "Q2E.3_A": Q("Quanh chim bồ câu là những vòng sáng trắng vàng. Bạn thấy ánh sáng ấy đến từ đâu?", [
   ("Từ trời", "Bạn thấy nó đến từ trời.", None),
   ("Từ chính chim bồ câu", "Bạn thấy nó tỏa ra từ chính chim bồ câu.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, ánh sáng ấy không đổ bóng.", None),
 ], fb="Tia sáng được vẽ đè lên phong cảnh đã hoàn tất.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Ngai vàng và tấm gấm sau lưng ánh lên màu vàng kim. Bạn thấy màu vàng ấy tạo cảm giác gì?", [
   ("Quý giá", "Bạn thấy quý giá.", None),
   ("Ấm áp", "Bạn thấy ấm áp.", None),
   ("Xa vời", "Bạn thấy xa vời.", None),
 ], fb="Màu vàng kim làm ngai nổi bật giữa tầng trên.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Đồng cỏ xanh sáng đều khắp tầng dưới. Bạn thấy ánh sáng ấy giống buổi nào trong ngày?", [
   ("Buổi sáng", "Bạn thấy như buổi sáng.", None),
   ("Buổi trưa", "Bạn thấy như buổi trưa.", None),
   ("Không giống buổi nào", "Bạn thấy nó không giống buổi nào.", None),
 ], fb="Ánh sáng ở đồng cỏ như của một ngày không có đêm.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to tầng trên bên phải rồi đó: một thiên thần áo gấm đen vàng ngồi chơi đàn ống; những ống kim loại bạc phản chiếu ánh sáng, phía sau là đàn hạc và đàn viol của các thiên thần khác. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Âm thanh", "Bạn thấy nó thêm âm thanh.", None),
   ("Sự tỉ mỉ", "Bạn thấy sự tỉ mỉ của họa sĩ.", None),
   ("Ánh kim loại thật", "Bạn thấy ánh kim loại như thật.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn tấm thứ hai từ phải sang ở tầng trên nhé.", None),
 ], fb="Cây đàn được vẽ chính xác đến mức người ta làm lại được một cây chơi được.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi kỹ thuật vẽ, vì sao màu và ánh sáng đẹp", "C8")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Nhân vật trên ngai ở tầng trên và Con Chiên ở tầng dưới nằm trên cùng một trục. Bạn thấy hai hình ấy nói chuyện với nhau thế nào?",
   "Nếu dời Con Chiên sang một bên, bạn nghĩ bàn thờ có còn vững như bây giờ không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Các thẩm phán cưỡi ngựa đi về phía Con Chiên. Bạn thấy họ đến để làm gì?",
   "Nếu tấm thẩm phán gốc không bao giờ trở về, bạn thấy bàn thờ thiếu đi điều gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Thiên thần hát đứng cạnh nhân vật trên ngai. Bạn thấy tiếng hát ấy dành cho ai?",
   "Nếu thiên thần có cánh như thường lệ, bạn nghĩ tầng trên sẽ khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Thiên thần và thẩm phán đều có gương mặt riêng như người thật. Bạn thấy Van Eyck quan tâm điều gì ở con người?",
   "Nếu mọi gương mặt đều giống nhau, bạn có còn tin vào cảnh ấy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Bàn thờ chỉ mở vào ngày lễ, và Con Chiên ở ngay trung tâm. Bạn thấy người xem thời ấy nhìn gì trước tiên?",
   "Nếu ánh sáng thiêng quanh chim bồ câu biến mất, bạn nghĩ đồng cỏ sẽ trông thế nào?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Ống đàn kim loại phản chiếu ánh sáng, miệng thiên thần mở như đang hát. Bạn thấy bàn thờ có 'âm thanh' không?",
   "Nếu bỏ hai tấm thiên thần đi, bạn nghĩ tầng trên có còn rộn ràng không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bàn thờ là gì?", [
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm.", q("Q3A.2_A")),
   ("Hân hoan", "Bạn thấy sự hân hoan.", q("Q3A.2_B")),
   ("Yên tĩnh", "Bạn thấy sự yên tĩnh.", q("Q3A.2_C")),
   ("Kinh ngạc", "Bạn thấy sự kinh ngạc trước chi tiết.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy trang nghiêm, hân hoan, yên tĩnh cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự trang nghiêm hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở ngai vàng", "Bạn thấy nó ở ngai vàng.", None),
   ("Ở hàng lối ngay ngắn", "Bạn thấy nó ở hàng lối ngay ngắn.", None),
   ("Ở ánh mắt nhìn thẳng", "Bạn thấy nó ở những ánh mắt nhìn thẳng ra.", None),
 ], fb="Bàn thờ được làm cho một nhà nguyện, để cầu nguyện trước nó.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự hân hoan ấy làm bạn thấy thế nào?", [
   ("Vui lây", "Bạn thấy vui lây.", None),
   ("Như dự lễ", "Bạn thấy như đang dự một ngày lễ.", None),
   ("Nhẹ nhõm", "Bạn thấy nhẹ nhõm.", None),
 ], fb="Bàn thờ mở ra vào ngày lễ, như chính nó là một lễ hội.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự hân hoan rõ hơn. Đó là chi tiết nào?", [
   ("Thiên thần hát", "Bạn chọn nhóm thiên thần hát.", q("Q3A.4")),
   ("Đoàn người kéo về", "Bạn chọn đoàn người kéo về.", q("Q3A.4")),
   ("Vẻ đẹp của thế giới", "Bạn chọn vẻ đẹp của cây cỏ, đồi núi; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự yên tĩnh rõ nhất ở đâu, theo bạn?", [
   ("Ở đồng cỏ", "Bạn thấy nó ở đồng cỏ.", None),
   ("Ở Đức Mẹ đọc sách", "Bạn thấy nó ở Đức Mẹ đọc sách.", None),
   ("Ở Con Chiên đứng yên", "Bạn thấy nó ở Con Chiên đứng yên.", None),
 ], fb="Dù đông người, không ai vội vã.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Chi tiết nào làm bạn kinh ngạc nhất?", [
   ("Ống đàn phản chiếu", "Bạn kinh ngạc với ống đàn phản chiếu.", None),
   ("Từng cái miệng hát", "Bạn kinh ngạc với từng cái miệng hát.", None),
   ("Cây cỏ từng loài", "Bạn kinh ngạc với cây cỏ vẽ từng loài.", None),
 ], fb="Cây cỏ ở đây được vẽ chính xác như sách thực vật học.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ tầng trên xuống tầng dưới, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ uy nghi đến gần gũi", "Bạn thấy từ uy nghi đến gần gũi.", None),
   ("Từ tĩnh đến động", "Bạn thấy từ tĩnh đến động.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trên xuống nhé.", None),
 ], fb="Hai tầng như hai cách nhìn cùng một niềm tin.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Con Chiên", "Bạn muốn nhìn lại Con Chiên, mình cùng quay về tầng dưới nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bàn thờ.", b("BRANCH_3B")),
   ("Trời và đất", "Bạn chọn nghĩ về vẻ đẹp trần gian bên cạnh hình ảnh thiêng liêng.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Bàn thờ vừa có những nhân vật uy nghi, vừa có cây cỏ, áo gấm, ánh kim loại như thật. Bạn thấy điều gì nổi bật hơn?", [
   ("Sự thiêng liêng", "Bạn thấy sự thiêng liêng nổi bật hơn.", None),
   ("Vẻ đẹp đời thực", "Bạn thấy vẻ đẹp đời thực nổi bật hơn.", None),
   ("Cả hai ngang nhau", "Bạn thấy cả hai ngang nhau.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cả hai vốn đan vào nhau.", None),
 ], fb="Van Eyck chăm chút vẻ đẹp trần gian không kém chủ đề tôn giáo.", d=q("Q3A.6"),
    **trig("Người dùng hỏi kỹ thuật vẽ", "C8")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bàn thờ này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy sự trang nghiêm.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đức tin sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý Con Chiên, người để ý thiên thần, người để ý ngựa.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng trong nhà nguyện, trước bàn thờ vừa mở ra vào ngày lễ. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người dự lễ", "Bạn thấy mình như người dự lễ.", q("Q3B.2_A")),
   ("Như một người trong đoàn", "Bạn thấy mình như một người trong đoàn đi tới Con Chiên.", q("Q3B.2_B")),
   ("Như người được nhìn", "Bạn thấy mình như người đang được nhìn.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người dự lễ, bạn sẽ đứng gần hay xa bàn thờ?", [
   ("Gần", "Bạn sẽ đứng gần để nhìn chi tiết.", None),
   ("Xa", "Bạn sẽ đứng xa để thấy cả bàn thờ.", None),
   ("Đổi chỗ nhiều lần", "Bạn sẽ đổi chỗ nhiều lần.", None),
 ], fb="Bàn thờ vừa cần nhìn xa vừa cần nhìn gần.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn nhập vào một đoàn người đi tới Con Chiên, bạn chọn đoàn nào?", [
   ("Các thẩm phán", "Bạn chọn đoàn thẩm phán.", None),
   ("Các ẩn sĩ", "Bạn chọn đoàn ẩn sĩ.", None),
   ("Người hành hương", "Bạn chọn đoàn người hành hương.", None),
 ], fb="Đoàn người kéo về từ bốn phía.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Cả nhân vật trên ngai lẫn Con Chiên đều nhìn thẳng ra. Bạn thấy bị nhìn như vậy thế nào?", [
   ("Như được gọi", "Bạn thấy như được gọi.", None),
   ("Hơi ngại", "Bạn thấy hơi ngại.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, ánh nhìn ấy mỗi người cảm một kiểu.", None),
 ], fb="Ánh nhìn thẳng kéo người xem vào bàn thờ.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng thiên thần chơi đàn ống quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy lắng nghe", "Bạn nghe thiên thần mời bạn lắng nghe.", None),
   ("Hát cùng chúng tôi", "Bạn nghe thiên thần mời bạn hát cùng.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, có lẽ thiên thần để bạn tự nghe.", None),
 ], fb="Cho một nhân vật cất lời là cách bước vào bức tranh từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Ngày khánh thành bàn thờ, con trai của công tước xứ Burgundy được rửa tội ngay trong nhà thờ ấy. Bạn nghĩ khách dự lễ hôm ấy đứng trước bàn thờ sẽ làm gì?", [
   ("Trầm trồ", "Bạn nghĩ họ sẽ trầm trồ.", None),
   ("Cầu nguyện", "Bạn nghĩ họ sẽ cầu nguyện.", None),
   ("Tìm người đặt vẽ", "Bạn nghĩ họ sẽ tìm chân dung người đặt vẽ.", None),
 ], fb="Bàn thờ cũng là cách để người đặt vẽ khẳng định vị thế của mình.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi ai đặt vẽ, vẽ để làm gì", "C2")),
}

B3C = {
 "Q3C.1": Q("Van Eyck chăm chút cây cỏ, áo gấm, ánh kim loại không kém những hình ảnh thiêng liêng. Bạn thấy vẻ đẹp trần gian ấy làm gì cho bàn thờ?", [
   ("Làm điều thiêng gần hơn", "Bạn thấy nó làm điều thiêng gần hơn.", q("Q3C.2_A")),
   ("Làm người xem tin hơn", "Bạn thấy nó làm người xem tin hơn.", q("Q3C.2_B")),
   ("Làm phân tán", "Bạn thấy nó làm người xem phân tán.", q("Q3C.2_C")),
 ], fb="Bàn thờ này đánh dấu bước chuyển từ lối vẽ lý tưởng hóa sang quan sát tự nhiên."),
 "Q3C.2_A": Q("Nhớ lại một khoảnh khắc bạn thấy cảnh vật quanh mình đẹp đến lạ. Bạn thấy cảm giác ấy có giống bàn thờ không?", [
   ("Có, rất giống", "Bạn nhận ra vẻ đẹp thường ngày cũng có thể thiêng liêng.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, ảnh và phim cũng dùng chi tiết thật để làm ta tin. Bạn thấy cách làm của Van Eyck có giống không?", [
   ("Rất giống", "Bạn thấy rất giống.", None),
   ("Một phần", "Bạn thấy giống một phần.", None),
   ("Không", "Bạn thấy không giống.", None),
 ], fb="Chi tiết thật là một cách thuyết phục người xem.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có người thấy chi tiết quá nhiều làm mắt khó dừng lại. Bạn thấy Van Eyck giữ người xem tập trung bằng cách nào?", [
   ("Bằng trục giữa", "Bạn thấy bằng trục thẳng đứng ở giữa.", None),
   ("Bằng ánh sáng", "Bạn thấy bằng ánh sáng quanh Con Chiên.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn xem mắt mình dừng ở đâu nhé.", None),
 ], fb="Mọi đoàn người, mọi tia sáng đều hướng về Con Chiên.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bàn thờ như câu chuyện về trời và đất. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bàn thờ như câu chuyện về trời và đất. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bàn thờ có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bàn thờ gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại Con Chiên", "Bạn muốn nhìn lại Con Chiên, mình cùng quay về tầng dưới nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, ai đặt vẽ?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Con Chiên và trục giữa?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Nhân vật trên ngai?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Adam và Eva?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Tấm tranh bị đánh cắp?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Hành trình lưu lạc?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Lần trùng tu?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Hubert van Eyck bắt đầu, Jan van Eyck hoàn thành; thương gia Joos Vijd và vợ đặt vẽ cho nhà nguyện gia đình, vì họ không có con. Biết vậy, bạn nhìn bàn thờ khác đi không?", [
   ("Có, thấy nó như lời tưởng nhớ", "Bạn thấy bàn thờ như một lời tưởng nhớ.", S4),
   ("Có, thấy tình anh em", "Bạn thấy tình anh em của hai họa sĩ.", S4),
   ("Không khác lắm", "Bạn thấy bàn thờ vẫn đứng vững một mình.", S4),
 ], fb="Biết ai làm nên bàn thờ giúp mình hiểu nó được làm vì điều gì."),
 "Q3D.2_B": Q("Máu Con Chiên chảy vào chén vàng; Đấng trên ngai, chim bồ câu, Con Chiên, đài phun nước nằm trên một trục, gợi tới Ba Ngôi. Bạn có muốn nhìn lại Con Chiên không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về tầng dưới nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Nhân vật áo đỏ có thể là Chúa Cha, Chúa Kitô hay cả Ba Ngôi; chim bồ nông trên tấm gấm nói về sự hy sinh. Bạn có muốn nhìn lại ngai vàng không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về ngai vàng nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một câu hỏi chưa có lời đáp làm bàn thờ thêm sâu."),
 "Q3D.2_D": Q("Adam và Eva gần bằng người thật, mắt nhìn xuống buồn bã; bàn chân Adam như bước ra khỏi hốc tường. Từng có hoàng đế đòi gỡ hai tấm này xuống. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Vẻ buồn của họ", "Bạn thấy vẻ buồn của họ đáng nhớ nhất.", S4),
   ("Bàn chân bước ra", "Bạn thấy bàn chân bước ra khỏi khung đáng nhớ nhất.", S4),
   ("Câu chuyện bị gỡ xuống", "Bạn thấy câu chuyện bị gỡ xuống đáng nhớ nhất.", S4),
 ], fb="Hai tấm ấy từng bị thay bằng bản sao vẽ thêm áo."),
 "Q3D.2_E": Q("Năm 1934, tấm Thẩm phán bị đánh cắp và đến nay vẫn mất tích; tấm ta thấy là bản chép. Bạn có muốn nhìn lại đoàn thẩm phán không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về đoàn thẩm phán nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một bí ẩn chưa có lời giải."),
 "Q3D.2_F": Q("Bàn thờ từng sang Paris, Berlin, bị giấu trong mỏ muối, rồi được nhóm 'Monuments Men' tìm lại. Bạn thấy chặng nào đáng nhớ nhất?", [
   ("Paris", "Bạn thấy chặng Paris đáng nhớ nhất.", None),
   ("Mỏ muối", "Bạn thấy chặng mỏ muối đáng nhớ nhất.", None),
   ("Ngày trở về", "Bạn thấy ngày trở về đáng nhớ nhất.", None),
 ], fb="Bàn thờ trải qua 13 vụ phạm pháp, bảy lần bị trộm.", d=S4),
 "Q3D.2_G": Q("Lần trùng tu kéo dài nhiều năm, khách xem được qua tấm kính; gương mặt gốc của Con Chiên lộ ra, rất giống người. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Gương mặt Con Chiên", "Bạn thấy gương mặt Con Chiên đáng nhớ nhất.", S4),
   ("Được xem thợ làm việc", "Bạn thấy việc được xem thợ trùng tu đáng nhớ nhất.", S4),
   ("Lớp sơn vẽ đè", "Bạn thấy chuyện lớp sơn vẽ đè đáng nhớ nhất.", S4),
 ], fb="Trùng tu giúp ta thấy lại bàn thờ gần như lúc mới vẽ."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bàn thờ. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bàn thờ qua mắt ai?", [
   ("Qua mắt Joos Vijd", "Bạn nhìn từ người đặt vẽ: một món quà để lại tên tuổi.", None),
   ("Qua mắt thiên thần hát", "Bạn nhìn từ một thiên thần: hát cho Đấng trên ngai.", None),
   ("Qua mắt người thẩm phán", "Bạn nhìn từ một thẩm phán: đi đường dài tới Con Chiên.", None),
   ("Qua mắt Jan van Eyck", "Bạn nhìn từ họa sĩ: hoàn thành công trình anh trai bắt đầu.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bàn thờ qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước bàn thờ rực rỡ ấy cũng là một nguồn hiểu rất thật.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào những gì đã đọc, và thông tin ấy giúp bạn nhìn rõ hơn những gì vốn có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, thông tin đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã nhìn Con Chiên trắng trên bàn thờ đỏ, dưới chim bồ câu tỏa sáng.",
  "Bạn đã để ý nhân vật áo đỏ đội mũ ba tầng ngự trên ngai, giữa Đức Mẹ và Thánh Gioan.",
  "Bạn nhớ tám thiên thần không cánh, miệng há ra mỗi người một giọng.",
  "Bạn đã nhìn đoàn thẩm phán cưỡi ngựa, tấm tranh mà bản gốc vẫn còn mất tích.",
  "Bạn nhớ ống đàn kim loại phản chiếu ánh sáng và trục thẳng nối trời với đất.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
