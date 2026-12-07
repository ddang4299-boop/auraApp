"""Kịch bản Socratic: Trận San Romano (Paolo Uccello, tấm ở London). Chạy: python content/paintings/battle-of-san-romano/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Battle of San Romano"
BRIEF = {
 "title_vi": "Trận San Romano", "artist_vi": "Paolo Uccello", "painting_type": "figure",
 "figure_terms": "Niccolò da Tolentino và các kỵ sĩ",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Niccolò da Tolentino, người chỉ huy", "short": "Người chỉ huy",
   "keywords": ["chỉ huy", "niccolò", "tolentino", "mũ đỏ", "mũ lớn", "ngựa trắng", "gậy chỉ huy"]},
  {"id": "BRANCH_2B", "title": "Ngựa và áo giáp", "short": "Ngựa và áo giáp",
   "keywords": ["con ngựa", "ngựa đen", "áo giáp", "dây cương", "kỵ sĩ", "mũ sắt", "bạc", "vàng"]},
  {"id": "BRANCH_2C", "title": "Giáo gãy và người lính ngã", "short": "Mặt đất chiến trường",
   "keywords": ["giáo gãy", "người lính ngã", "mặt đất", "thẳng hàng", "phối cảnh", "nằm sấp"]},
  {"id": "BRANCH_2D", "title": "Đồi ruộng và hai kỵ sĩ đưa tin", "short": "Đồi ruộng phía sau",
   "keywords": ["đồi", "ruộng", "phía sau", "hai kỵ sĩ", "đưa tin", "người nhỏ", "hậu cảnh"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "trận đánh vừa dữ dội vừa đứng yên như một sân khấu"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "tranh được treo cao trên tường, người xem nhìn lên"},
                 "BRANCH_3C": {"title": "Chiến tranh như một buổi diễn", "focus": "trận đánh được dàn dựng như nghi lễ, như sân khấu"}},
 "facts": [
  {"code": "C1", "topic": "Bộ ba tranh và trận đánh", "source": W, "keywords": ["ai vẽ", "trận gì", "1432", "siena", "florence", "ba tấm"],
   "trigger_condition": "Hỏi ai vẽ, trận San Romano là trận gì",
   "content": "'Trận San Romano' là bộ ba tấm tranh của họa sĩ Florence Paolo Uccello, vẽ những sự kiện trong trận đánh năm 1432 giữa quân Florence và quân Siena. Tranh vẽ bằng màu tempera trứng trên gỗ, mỗi tấm dài hơn 3 mét. Theo National Gallery, bộ tranh được một người nhà Bartolini Salimbeni ở Florence đặt vẽ, vào khoảng 1435–1460; tấm ở London có lẽ vẽ khoảng 1438–1440."},
  {"code": "C2", "topic": "Lorenzo de' Medici và ba tấm tranh", "source": W, "keywords": ["medici", "lorenzo", "ba tấm ở đâu", "london", "louvre", "uffizi"],
   "trigger_condition": "Hỏi ba tấm tranh nay ở đâu, Medici",
   "content": "Thế kỷ 15 người ta rất mê bộ tranh. Lorenzo de' Medici thèm muốn chúng đến mức mua một tấm và cho người cưỡng ép mang hai tấm kia về cung điện Medici. Nay ba tấm chia ra ba nơi: Phòng trưng bày Quốc gia London, Phòng trưng bày Uffizi ở Florence và Bảo tàng Louvre ở Paris. Bộ tranh cũng hiếm vì là một đơn đặt hàng lớn không mang đề tài tôn giáo."},
  {"code": "C3", "topic": "Thứ tự và giờ trong ngày", "source": W, "certainty": "contested", "keywords": ["thứ tự", "bình minh", "giữa trưa", "hoàng hôn", "mấy giờ"],
   "trigger_condition": "Hỏi thứ tự ba tấm, có phải vẽ các giờ khác nhau",
   "content": "Thứ tự được nhiều nhà nghiên cứu đồng ý là: London, Florence, Paris. Có thể ba tấm vẽ ba thời điểm trong ngày: bình minh (London), giữa trưa (Florence) và chạng vạng (Paris), vì trận đánh kéo dài sáu bảy tiếng. Tấm ở Uffizi có lẽ là tấm giữa và là tấm duy nhất có chữ ký của họa sĩ."},
  {"code": "C4", "topic": "Niccolò da Tolentino", "source": W, "keywords": ["niccolò", "tolentino", "mũ", "không đội mũ sắt", "liều lĩnh", "chỉ huy"],
   "trigger_condition": "Hỏi người đội mũ đỏ vàng là ai",
   "content": "Trong tấm ở London, Niccolò da Tolentino, đội chiếc mũ lớn hoa văn vàng đỏ, dẫn đầu kỵ binh Florence. Ông nổi tiếng liều lĩnh và ở đây không hề đội mũ sắt."},
  {"code": "C5", "topic": "Hai kỵ sĩ đưa tin", "source": W, "keywords": ["hai kỵ sĩ", "đưa tin", "cầu viện", "attendolo", "phía trên"],
   "trigger_condition": "Hỏi hai kỵ sĩ nhỏ trên đồi là ai",
   "content": "Ở giữa phía trên tranh là cảnh hai sứ giả lên đường: Niccolò gửi họ đi báo cho đạo quân đồng minh của Attendolo đến tiếp viện gấp, vì ông đang đối mặt với một lực lượng mạnh hơn."},
  {"code": "C6", "topic": "Giáo gãy và phối cảnh", "source": W, "keywords": ["giáo gãy", "phối cảnh", "thẳng hàng", "người lính ngã", "đường thẳng"],
   "trigger_condition": "Hỏi vì sao giáo gãy nằm thẳng hàng, về phối cảnh",
   "content": "Ở tiền cảnh, những ngọn giáo gãy và một người lính chết được xếp cẩn thận theo những đường thẳng chạy vào sâu, để tạo cảm giác phối cảnh. Bộ tranh quan trọng vì cho thấy sự phát triển của phối cảnh đường thẳng trong hội họa Phục Hưng Ý thời kỳ đầu."},
  {"code": "C7", "topic": "Phong cảnh như tấm thảm, trận đánh như sân khấu", "source": W, "keywords": ["sân khấu", "tấm thảm", "phong cảnh", "nghi lễ", "dựng đứng"],
   "trigger_condition": "Hỏi vì sao phong cảnh phía sau dựng đứng, trông như sân khấu",
   "content": "Giống một tấm thảm treo tường, phong cảnh dựng đứng lên trên mặt tranh thay vì lùi sâu vào xa. Phông nền như vậy cùng tiền cảnh như một sân khấu khiến trận đánh giống một buổi lễ, một màn kịch."},
  {"code": "C8", "topic": "Treo cao trên tường", "source": W, "keywords": ["treo cao", "căn phòng", "ba bức tường", "góc nhìn"],
   "trigger_condition": "Hỏi tranh được treo ở đâu, vì sao phối cảnh trông lạ",
   "content": "Ba tấm tranh được làm để treo cao trên ba bức tường của một căn phòng, và phối cảnh được tính theo độ cao ấy. Điều này giải thích nhiều chỗ phối cảnh trông 'sai' khi xem qua ảnh hay ở độ cao thường trong bảo tàng."},
  {"code": "C9", "topic": "Lá vàng và lá bạc", "source": W, "keywords": ["vàng", "bạc", "áo giáp", "màu đen", "xỉn màu", "oxy hóa"],
   "trigger_condition": "Hỏi vì sao áo giáp màu xám đen, về vàng bạc trong tranh",
   "content": "Nhiều chỗ trong tranh được phủ lá vàng và lá bạc. Lá vàng, như trên đồ trang trí dây cương, vẫn sáng; còn lá bạc, nhất là trên áo giáp, đã bị oxy hóa thành xám xỉn hoặc đen. Ban đầu, lớp bạc được đánh bóng hẳn sáng lóa. Cả ba tấm đều đã bị thời gian và những lần phục chế sớm làm hư hại một phần."},
  {"code": "C10", "topic": "Bộ tranh trong phim ảnh", "source": W, "keywords": ["phim", "bbc", "the borgias", "a room with a view", "nổi tiếng"],
   "trigger_condition": "Hỏi bức tranh xuất hiện ở đâu, nổi tiếng thế nào",
   "content": "Bộ tranh là đề tài một tập phim tài liệu của BBC (2005). Tấm ở London và tấm ở Louvre xuất hiện trong phim truyền hình The Borgias (2011); phim A Room with a View (1985) có một cảnh quay tại National Gallery với bức tranh phía sau."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Người đội mũ đỏ vàng là ai?",
                     "Vì sao áo giáp có màu xám đen?", "Ba tấm tranh nay ở đâu?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: các kỵ sĩ mặc giáp, ngựa chồm lên, giáo chĩa khắp nơi, và đồi ruộng phía sau. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Dữ dội", "Bạn cảm được sự dữ dội: giáo đâm, ngựa chồm, người ngã.", q("Q1.1_A")),
   ("Đứng yên như tượng", "Bạn thấy lạ: trận đánh mà mọi thứ như đứng yên, như những con rối.", q("Q1.1_B")),
   ("Như một sân khấu", "Bạn thấy trận đánh như một vở diễn trên sân khấu.", q("Q1.1_C")),
   ("Rối mắt", "Bạn thấy rối mắt: giáo, ngựa, người chồng lên nhau.", q("Q1.1_D")),
   ("Hào hùng", "Bạn thấy sự hào hùng của người chỉ huy trên ngựa trắng.", q("Q1.1_E")),
   ("Như đồ chơi", "Bạn thấy những con ngựa tròn trịa như ngựa gỗ đồ chơi.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự dữ dội trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ngựa đen chồm lên", "Bạn thấy sự dữ dội ở những con ngựa chồm lên, đá chân.", b("BRANCH_2B")),
   ("Người lính ngã", "Bạn thấy người lính nằm dưới đất giữa giáo gãy.", b("BRANCH_2C")),
   ("Những ngọn giáo chĩa chéo", "Bạn thấy những ngọn giáo dài đâm chéo khắp không trung.", b("BRANCH_2E")),
   ("Mũ lớn đỏ vàng", "Bạn thấy người chỉ huy lao lên phía trước, không đội mũ sắt.", b("BRANCH_2A")),
 ], fb="Mình cùng tìm xem sự dữ dội ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Cảm giác đứng yên thường đến từ cách vẽ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Con ngựa trắng", "Bạn thấy con ngựa trắng tròn trịa, đứng yên như tượng.", b("BRANCH_2B")),
   ("Giáo gãy nằm thẳng hàng", "Bạn thấy giáo gãy nằm ngay ngắn như được xếp.", b("BRANCH_2C")),
   ("Những người nhỏ trên đồi", "Bạn thấy những người nhỏ phía sau như những con rối.", b("BRANCH_2D")),
   ("Màu sắc phẳng", "Bạn thấy màu sắc phẳng, ít bóng đổ, như tranh trang trí.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm vì sao trận đánh lại đứng yên nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác sân khấu đến từ cách sắp xếp. Bạn thấy nó rõ nhất ở đâu?", [
   ("Mặt đất như sàn diễn", "Bạn thấy mặt đất hồng phẳng như sàn sân khấu.", b("BRANCH_2C")),
   ("Đồi ruộng như phông nền", "Bạn thấy đồi ruộng dựng đứng như tấm phông vẽ.", b("BRANCH_2D")),
   ("Người chỉ huy ở giữa", "Bạn thấy người chỉ huy đứng giữa như diễn viên chính.", b("BRANCH_2A")),
   ("Những ngọn giáo chĩa chéo", "Bạn thấy những ngọn giáo như đạo cụ được sắp đặt.", b("BRANCH_2E")),
 ], fb="Mình cùng xem sân khấu ấy được dựng ra sao nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Bức tranh có rất nhiều thứ. Phần nào làm bạn rối mắt nhất?", [
   ("Những ngọn giáo chĩa chéo", "Bạn thấy rối nhất ở những ngọn giáo chĩa chéo nhau.", b("BRANCH_2E")),
   ("Những chân ngựa", "Bạn thấy rối ở những chân ngựa chồng lên nhau.", b("BRANCH_2B")),
   ("Mặt đất ngổn ngang", "Bạn thấy mặt đất ngổn ngang giáo gãy, mũ giáp.", b("BRANCH_2C")),
   ("Người chỉ huy ở giữa", "Bạn muốn bắt đầu từ chỗ rõ nhất: người chỉ huy ở giữa.", b("BRANCH_2A")),
 ], fb="Mình cùng gỡ từng lớp của trận đánh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự hào hùng thường gắn với người dẫn đầu. Bạn thấy nó ở đâu?", [
   ("Mũ lớn đỏ vàng", "Bạn để ý chiếc mũ lớn đỏ vàng nổi bật nhất trận.", b("BRANCH_2A")),
   ("Con ngựa trắng", "Bạn để ý con ngựa trắng chồm lên giữa trận.", b("BRANCH_2B")),
   ("Hai kỵ sĩ đưa tin", "Bạn để ý hai kỵ sĩ nhỏ phi lên đồi phía sau.", b("BRANCH_2D")),
   ("Lá vàng lấp lánh", "Bạn để ý những đĩa vàng lấp lánh trên dây cương.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự hào hùng ấy được dựng lên thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác đồ chơi đến từ đâu, theo bạn?", [
   ("Con ngựa trắng", "Bạn thấy con ngựa trắng tròn như ngựa gỗ.", b("BRANCH_2B")),
   ("Những người nhỏ trên đồi", "Bạn thấy những người lính nhỏ như lính chì.", b("BRANCH_2D")),
   ("Giáo gãy nằm thẳng hàng", "Bạn thấy giáo gãy như que đồ chơi được xếp.", b("BRANCH_2C")),
   ("Màu sắc phẳng", "Bạn thấy màu sắc tươi và phẳng như đồ chơi sơn.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem vì sao trận đánh trông như đồ chơi nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người chỉ huy", "Bạn chọn người đội mũ đỏ vàng, mình cùng nhìn ông nhé.", b("BRANCH_2A")),
   ("Ngựa và áo giáp", "Bạn chọn những con ngựa và áo giáp, mình cùng nhìn kỹ nhé.", b("BRANCH_2B")),
   ("Mặt đất chiến trường", "Bạn chọn mặt đất, mình cùng nhìn giáo gãy và người lính ngã nhé.", b("BRANCH_2C")),
   ("Đồi ruộng phía sau", "Bạn chọn phía sau, mình cùng nhìn đồi ruộng và những người nhỏ nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn những ngọn giáo và cách cả trận đánh được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh lớn.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người chỉ huy ở giữa tranh nhé. Điều gì ở ông thu hút bạn đầu tiên?", [
   ("Mũ lớn đỏ vàng", "Bạn để ý chiếc mũ lớn đỏ vàng hoa văn.", q("Q2A.2_A")),
   ("Không đội mũ sắt", "Bạn để ý ông là người duy nhất để lộ mặt.", q("Q2A.2_B")),
   ("Cây gậy chỉ huy", "Bạn để ý cây gậy ông giơ về phía trước.", q("Q2A.2_C")),
   ("Con ngựa trắng", "Bạn để ý con ngựa trắng ông cưỡi.", q("Q2A.2_C")),
 ], fb="Người chỉ huy là tâm điểm của cả trận đánh."),
 "Q2A.2_A": Q("Mình đã phóng to người chỉ huy trên màn hình rồi đó: chiếc mũ lớn đỏ vàng, gương mặt lộ ra, ngồi trên ngựa trắng. Ông cho bạn cảm giác gì?", [
   ("Oai phong", "Bạn thấy ông oai phong, nổi bật giữa đám người mặc giáp.", None),
   ("Bình tĩnh", "Bạn thấy gương mặt ông bình tĩnh lạ lùng giữa trận.", None),
   ("Liều lĩnh", "Bạn thấy ông liều lĩnh khi không che đầu.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so ông với những người xung quanh nhé.", None),
 ], fb="Chiếc mũ đỏ vàng giúp người xem nhận ra ông ngay.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Người chỉ huy là Niccolò da Tolentino, dẫn đầu kỵ binh Florence. Bạn nghĩ vì sao họa sĩ cho ông đội một chiếc mũ thật lớn và sặc sỡ?", [
   ("Để dễ nhận ra", "Bạn nghĩ để người xem nhận ra ông ngay giữa trận.", None),
   ("Để tôn vinh ông", "Bạn nghĩ để tôn vinh người anh hùng của Florence.", None),
   ("Vì ông thật sự đội như vậy", "Bạn nghĩ đó là chiếc mũ ông đội thật.", None),
 ], fb="Bộ tranh được đặt vẽ ở Florence, nên người hùng là người Florence.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi người chỉ huy là ai", "C4")),
 "Q2A.4_A": Q("Nếu phải đặt cho người chỉ huy một câu nói, bạn chọn câu nào?", [
   ("Tiến lên", "Bạn nghe ông hô \"tiến lên\".", None),
   ("Đi gọi viện binh", "Bạn nghe ông ra lệnh đi gọi viện binh.", None),
   ("Giữ vững hàng ngũ", "Bạn nghe ông nhắc giữ vững hàng ngũ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Mọi kỵ sĩ quanh ông đều đội mũ sắt kín mặt, chỉ có ông để đầu trần dưới chiếc mũ vải. Bạn thấy điều đó nói gì về ông?", [
   ("Dũng cảm", "Bạn thấy ông dũng cảm.", None),
   ("Liều lĩnh", "Bạn thấy ông liều lĩnh, coi thường nguy hiểm.", None),
   ("Tự tin", "Bạn thấy ông tự tin mình sẽ thắng.", None),
 ], fb="Niccolò nổi tiếng là người liều lĩnh.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi vì sao ông không đội mũ sắt", "C4")),
 "Q2A.3_B": Q("Những kỵ sĩ đội mũ sắt kín mặt, không ai thấy được gương mặt họ. Bạn thấy họ thế nào so với người chỉ huy?", [
   ("Như những cỗ máy", "Bạn thấy họ như những cỗ máy bằng kim loại.", None),
   ("Như đám đông vô danh", "Bạn thấy họ như đám đông không tên.", None),
   ("Làm ông nổi bật hơn", "Bạn thấy họ làm người chỉ huy nổi bật hơn.", None),
 ], fb="Gương mặt duy nhất giữa những chiếc mũ sắt là một cách làm nổi bật.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Ông giơ cây gậy chỉ huy về phía trước, con ngựa trắng chồm lên. Bạn thấy tư thế ấy thế nào?", [
   ("Như đang ra lệnh", "Bạn thấy ông như đang ra lệnh tấn công.", None),
   ("Như một bức tượng", "Bạn thấy ông như một bức tượng kỵ sĩ.", None),
   ("Hơi cứng", "Bạn thấy tư thế hơi cứng, như đứng yên.", None),
 ], fb="Uccello vẽ chuyển động như những khối hình được sắp đặt.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu người chỉ huy đứng ở góc tranh thay vì ở giữa, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Mất tâm điểm", "Bạn thấy trận đánh sẽ mất tâm điểm.", None),
   ("Trận đánh rối hơn", "Bạn thấy mắt sẽ không biết bắt đầu từ đâu.", None),
   ("Không khác mấy", "Bạn thấy chiếc mũ đỏ vẫn đủ nổi bật ở bất cứ đâu.", None),
 ], fb="Thử dời một nhân vật là cách thấy vị trí của họ quan trọng thế nào.", d=b("BRANCH_3B")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn những con ngựa và áo giáp nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Dây cương đính vàng", "Bạn để ý những đĩa vàng tròn trên dây cương.", q("Q2B.2_A")),
   ("Áo giáp xám đen", "Bạn để ý áo giáp xám đen của các kỵ sĩ.", q("Q2B.2_B")),
   ("Ngựa đen chồm lên", "Bạn để ý con ngựa đen to lớn ở giữa.", q("Q2B.2_C")),
   ("Con ngựa trắng", "Bạn để ý con ngựa trắng tròn trịa như tượng.", q("Q2B.2_C")),
 ], fb="Ngựa và áo giáp chiếm gần hết chiến trường."),
 "Q2B.2_A": Q("Mình đã phóng to dây cương ngựa trắng trên màn hình rồi đó: những đĩa vàng tròn vẫn còn sáng. Chi tiết ấy gợi cho bạn điều gì?", [
   ("Sự giàu có", "Bạn thấy sự giàu có của các kỵ sĩ.", None),
   ("Một ngày lễ", "Bạn thấy ngựa được trang trí như đi dự lễ.", None),
   ("Trang trí đẹp", "Bạn thấy chúng làm bức tranh lấp lánh.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm thêm những chỗ có màu vàng nhé.", None),
 ], fb="Nhiều chỗ trong tranh được phủ lá vàng thật.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi về vàng trong tranh", "C9")),
 "Q2B.3_A": Q("Vàng trên dây cương vẫn sáng sau gần sáu trăm năm. Bạn thử tưởng tượng lúc mới vẽ, cả bức tranh sẽ trông thế nào?", [
   ("Lấp lánh rực rỡ", "Bạn tưởng tượng cả bức tranh lấp lánh dưới ánh nến.", None),
   ("Như một món đồ quý", "Bạn tưởng tượng bức tranh như một món đồ trang sức lớn.", None),
   ("Mình khó tưởng tượng", "Bạn thấy khó hình dung, vì giờ tranh đã trầm đi nhiều.", None),
 ], fb="Thời gian đã làm bức tranh trầm hơn nhiều so với lúc mới vẽ.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Bạn thấy trang trí lộng lẫy như vậy có hợp với một trận đánh không?", [
   ("Hợp, vì là tranh mừng chiến thắng", "Bạn thấy hợp, vì tranh để tôn vinh chiến thắng.", None),
   ("Không hợp, chiến tranh đâu đẹp vậy", "Bạn thấy chiến tranh thật không lộng lẫy như vậy.", None),
   ("Như một buổi diễn", "Bạn thấy trận đánh như buổi diễn, nên lộng lẫy là phải.", None),
 ], fb="Chiến tranh trong tranh này giống một buổi lễ hơn một cuộc tàn sát.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Áo giáp của các kỵ sĩ giờ có màu xám, có chỗ đen sẫm. Bạn nghĩ ban đầu nó có màu gì?", [
   ("Màu bạc sáng", "Bạn nghĩ ban đầu áo giáp bạc sáng.", None),
   ("Vẫn xám như vậy", "Bạn nghĩ họa sĩ vẽ xám từ đầu.", None),
   ("Mình không đoán được", "Không sao, mình kể thêm ở câu sau nhé.", None),
 ], fb="Áo giáp từng được phủ lá bạc.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Áo giáp từng được phủ lá bạc đánh bóng, nhưng bạc đã xỉn thành xám đen. Biết vậy, bạn thấy bức tranh hôm nay thế nào?", [
   ("Tiếc", "Bạn thấy tiếc vì không còn thấy ánh bạc sáng lóa.", None),
   ("Vẫn đẹp theo cách khác", "Bạn thấy màu xám đen hôm nay cũng có vẻ đẹp riêng.", None),
   ("Tò mò về phục chế", "Bạn tò mò liệu có thể làm sáng lại không.", None),
 ], fb="Bức tranh hôm nay khác với bức tranh người xưa đã thấy.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao áo giáp màu đen", "C9")),
 "Q2B.2_C": Q("Những con ngựa tròn trịa, chân giơ cao, như những con ngựa gỗ. Bạn thấy chúng thế nào?", [
   ("Như đồ chơi", "Bạn thấy chúng như ngựa gỗ đồ chơi.", None),
   ("Mạnh mẽ", "Bạn thấy chúng to khỏe, đầy sức mạnh.", None),
   ("Như tượng", "Bạn thấy chúng đứng yên như tượng.", None),
 ], fb="Uccello vẽ ngựa như những khối hình học tròn.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Con ngựa trắng và con ngựa đen đứng cạnh nhau ở giữa tranh. Bạn thấy hai màu ấy làm gì?", [
   ("Tạo tương phản", "Bạn thấy trắng đen làm nhau nổi bật.", None),
   ("Tạo nhịp", "Bạn thấy trắng đen xen kẽ tạo nhịp cho trận đánh.", None),
   ("Như hai phe", "Bạn thấy chúng như hai phe đối đầu.", None),
 ], fb="Sáng tối xen kẽ giúp mắt đọc được từng con ngựa.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn xuống mặt đất chiến trường nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người lính ngã", "Bạn để ý người lính nằm sấp trên đất.", q("Q2C.2_A")),
   ("Giáo gãy nằm thẳng hàng", "Bạn để ý những ngọn giáo gãy nằm song song.", q("Q2C.2_B")),
   ("Mũ giáp rơi", "Bạn để ý những chiếc mũ giáp rơi trên đất.", q("Q2C.2_B")),
   ("Mặt đất hồng", "Bạn để ý mặt đất màu hồng nhạt, phẳng như sàn.", q("Q2C.2_C")),
 ], fb="Mặt đất là nơi Uccello thử nghiệm phối cảnh."),
 "Q2C.2_A": Q("Mình đã phóng to người lính ngã trên màn hình rồi đó: anh nằm sấp, mặc giáp, giáo gãy quanh mình. Chi tiết ấy cho bạn cảm giác gì?", [
   ("Buồn", "Bạn thấy buồn trước một người đã ngã xuống.", None),
   ("Lạ, vì anh nằm quá ngay ngắn", "Bạn thấy lạ vì anh nằm ngay ngắn như được đặt.", None),
   ("Ít cảm xúc", "Bạn thấy cảnh chết không gợi nhiều cảm xúc, như một hình vẽ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hướng người anh nằm nhé.", None),
 ], fb="Người lính ngã được đặt theo một hướng có chủ ý.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người lính nằm dọc theo một đường thẳng chạy vào sâu trong tranh. Bạn nghĩ vì sao họa sĩ đặt anh như vậy?", [
   ("Để tạo chiều sâu", "Bạn nghĩ để tạo cảm giác mặt đất chạy sâu vào trong.", None),
   ("Để dẫn mắt", "Bạn nghĩ để dẫn mắt người xem vào giữa trận.", None),
   ("Tình cờ", "Bạn nghĩ có thể chỉ là tình cờ.", None),
 ], fb="Uccello xếp cả người ngã và giáo gãy theo đường phối cảnh.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi vì sao người lính nằm như vậy", "C6")),
 "Q2C.4_A": Q("Một cái chết được dùng để vẽ phối cảnh. Bạn thấy cách làm ấy thế nào?", [
   ("Thông minh", "Bạn thấy thông minh: mỗi thứ đều có việc trong bố cục.", None),
   ("Lạnh lùng", "Bạn thấy hơi lạnh lùng với người đã chết.", None),
   ("Hợp với một trận đánh như sân khấu", "Bạn thấy hợp với một trận đánh được dàn dựng.", None),
 ], fb="Với Uccello, phối cảnh quan trọng đến mức ông dùng mọi thứ để vẽ nó.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử nhìn những ngọn giáo gãy dưới đất: chúng nằm song song, cách đều, như được xếp. Bạn thấy chúng giống gì?", [
   ("Những đường kẻ", "Bạn thấy chúng như những đường kẻ trên giấy vẽ.", None),
   ("Que đồ chơi", "Bạn thấy chúng như que đồ chơi được xếp.", None),
   ("Một bàn cờ", "Bạn thấy mặt đất như một bàn cờ.", None),
 ], fb="Giáo gãy là những đường phối cảnh được ngụy trang.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi vì sao giáo gãy nằm thẳng hàng", "C6")),
 "Q2C.3_B": Q("Ngoài đời, giáo gãy trong trận đánh sẽ nằm lộn xộn. Ở đây chúng nằm ngay hàng. Bạn thấy điều đó làm gì cho bức tranh?", [
   ("Tạo trật tự", "Bạn thấy chúng tạo trật tự giữa hỗn loạn.", None),
   ("Tạo chiều sâu", "Bạn thấy chúng làm mặt đất lùi vào sâu.", None),
   ("Làm trận đánh bớt thật", "Bạn thấy trận đánh bớt thật, giống tranh vẽ hơn.", None),
 ], fb="Trật tự của phối cảnh đặt lên trên sự hỗn loạn của chiến tranh.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Mặt đất màu hồng nhạt, phẳng như sàn nhà, khác hẳn đồi ruộng phía sau. Bạn thấy nó giống gì?", [
   ("Sàn sân khấu", "Bạn thấy nó như sàn một sân khấu.", None),
   ("Một tấm thảm", "Bạn thấy nó như một tấm thảm trải.", None),
   ("Đất thật", "Bạn thấy nó vẫn là đất thật của chiến trường.", None),
 ], fb="Tiền cảnh như một sân khấu, phía sau như phông nền.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi vì sao trông như sân khấu", "C7")),
 "Q2C.3_C": Q("Nếu mặt đất đầy bùn, cỏ và đá như chiến trường thật, bạn nghĩ bức tranh sẽ khác đi ra sao?", [
   ("Thật hơn", "Bạn thấy trận đánh sẽ thật hơn, dữ dội hơn.", None),
   ("Mất phối cảnh rõ ràng", "Bạn thấy sẽ khó thấy những đường thẳng của phối cảnh.", None),
   ("Mất vẻ sân khấu", "Bạn thấy bức tranh sẽ mất vẻ một buổi diễn.", None),
 ], fb="Thử thay một mặt phẳng là cách thấy họa sĩ đã chọn kỹ thế nào.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn lên đồi ruộng phía sau nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hai kỵ sĩ đưa tin", "Bạn để ý hai kỵ sĩ nhỏ phi lên đồi.", q("Q2D.2_A")),
   ("Những người nhỏ trên đồi", "Bạn để ý những người lính nhỏ đang chạy, đang bắn.", q("Q2D.2_B")),
   ("Đồi ruộng dựng đứng", "Bạn để ý đồi ruộng dựng đứng như bức tường.", q("Q2D.2_C")),
   ("Hàng cây", "Bạn để ý những hàng cây nhỏ trên đồi.", q("Q2D.2_C")),
 ], fb="Phía sau là một thế giới nhỏ, tách khỏi trận đánh lớn."),
 "Q2D.2_A": Q("Mình đã phóng to hai kỵ sĩ nhỏ trên đồi trên màn hình rồi đó: họ phi lên dốc, rời xa trận đánh. Bạn nghĩ họ đi đâu?", [
   ("Đi gọi viện binh", "Bạn nghĩ họ đi gọi thêm quân đến giúp.", None),
   ("Chạy trốn", "Bạn nghĩ họ đang chạy trốn khỏi trận đánh.", None),
   ("Đi báo tin", "Bạn nghĩ họ đi báo tin về thành phố.", None),
   ("Mình không nhìn thấy họ", "Không sao, họ rất nhỏ; bạn thử nhìn đồi phía trên giữa tranh nhé.", None),
 ], fb="Họ là hai sứ giả đi cầu viện.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi hai kỵ sĩ là ai", "C5")),
 "Q2D.3_A": Q("Niccolò gửi hai sứ giả đi gọi đạo quân đồng minh đến gấp, vì ông đang đối mặt một lực lượng mạnh hơn. Biết vậy, bạn nhìn trận đánh khác đi không?", [
   ("Có, căng thẳng hơn", "Bạn thấy trận đánh căng thẳng hơn, quân Florence đang bị áp đảo.", None),
   ("Có, thấy ông dũng cảm hơn", "Bạn thấy Niccolò càng dũng cảm khi đánh với quân đông hơn.", None),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn trông bình thản như cũ.", None),
 ], fb="Một chi tiết nhỏ phía sau có thể đổi cả câu chuyện phía trước.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Hai sứ giả rất nhỏ, ở rất xa, dễ bị bỏ qua. Bạn nghĩ vì sao họa sĩ vẫn vẽ họ?", [
   ("Để kể đủ câu chuyện", "Bạn nghĩ để kể đủ câu chuyện của trận đánh.", None),
   ("Để người xem tìm", "Bạn nghĩ để người xem có thứ để tìm, để khám phá.", None),
   ("Để tạo chiều sâu", "Bạn nghĩ người nhỏ phía xa làm bức tranh sâu hơn.", None),
 ], fb="Những chi tiết nhỏ là phần thưởng cho người nhìn kỹ.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử nhìn những người nhỏ trên đồi: người chạy, người giương nỏ. Họ cho bạn cảm giác gì?", [
   ("Nhộn nhịp", "Bạn thấy đồi phía sau cũng nhộn nhịp.", None),
   ("Như một thế giới khác", "Bạn thấy họ như ở một thế giới khác, tách khỏi trận lớn.", None),
   ("Như lính chì", "Bạn thấy họ như những con lính chì nhỏ.", None),
 ], fb="Phía sau, cuộc sống và trận đánh vẫn tiếp diễn.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Những người ở xa nhỏ đi, nhưng đồi ruộng thì không lùi xa mà dựng đứng lên. Bạn thấy điều đó lạ không?", [
   ("Lạ", "Bạn thấy lạ, như phông nền dựng sau sân khấu.", None),
   ("Như tấm thảm treo", "Bạn thấy đồi ruộng như một tấm thảm treo tường.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn đường chân trời ở đâu nhé.", None),
 ], fb="Phong cảnh dựng đứng như tấm thảm, không lùi sâu vào xa.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi vì sao đồi dựng đứng", "C7")),
 "Q2D.2_C": Q("Đồi ruộng phía sau có những luống cày, hàng cây, lối đi. Bạn thấy chúng thế nào?", [
   ("Bình yên", "Bạn thấy đồi ruộng bình yên, trái ngược với trận đánh.", None),
   ("Như hoa văn", "Bạn thấy chúng như hoa văn trang trí.", None),
   ("Xa xôi", "Bạn thấy chúng xa, như một miền quê khác.", None),
 ], fb="Đồng ruộng phía sau nhắc rằng trận đánh diễn ra giữa vùng quê.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nếu bỏ đồi ruộng đi, thay bằng bầu trời, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Thoáng hơn", "Bạn thấy bức tranh sẽ thoáng hơn.", None),
   ("Mất câu chuyện phía sau", "Bạn thấy sẽ mất hai sứ giả và những người nhỏ.", None),
   ("Trận đánh nổi hơn", "Bạn thấy trận đánh phía trước sẽ nổi bật hơn.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy mắt mình đi theo đường nào?", [
   ("Theo những ngọn giáo", "Bạn thấy những ngọn giáo dài dẫn mắt chéo qua tranh.", None),
   ("Từ trái sang phải", "Bạn thấy kỵ binh như tiến từ trái sang phải.", None),
   ("Từ đất lên đồi", "Bạn thấy mắt đi từ mặt đất lên đồi ruộng phía sau.", None),
   ("Mình không chắc", "Không sao, bạn thử lần theo một ngọn giáo dài nhé.", None),
 ], fb="Những ngọn giáo là các đường dẫn mắt chính của bức tranh.", d=q("Q2E.2")),
 "Q2E.2": Q("Bên trái, giáo dựng đứng như một khu rừng; bên phải, giáo chĩa ngang vào nhau. Bạn thấy sự khác nhau ấy tạo cảm giác gì?", [
   ("Chờ và đánh", "Bạn thấy bên trái đang chờ, bên phải đang đánh.", None),
   ("Nhịp điệu", "Bạn thấy giáo tạo nhịp như những nốt nhạc.", None),
   ("Rối", "Bạn thấy hơi rối.", None),
 ], fb="Những ngọn giáo giữ nhịp cho cả trận đánh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tranh này được làm để treo cao trên tường. Hãy tưởng tượng bạn đứng dưới, ngước nhìn lên. Bạn nghĩ trận đánh sẽ trông thế nào?", [
   ("Như sân khấu trên cao", "Bạn thấy trận đánh như một sân khấu trên cao.", None),
   ("Phối cảnh đúng hơn", "Bạn nghĩ những chỗ trông lạ sẽ trở nên hợp lý.", None),
   ("Hùng vĩ hơn", "Bạn thấy kỵ sĩ sẽ cao lớn và hùng vĩ hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử ngửa đầu nhìn lại bức tranh nhé.", None),
 ], fb="Phối cảnh được tính cho người đứng dưới nhìn lên.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi tranh được treo ở đâu", "C8")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Con ngựa trắng", "Bạn thấy con ngựa trắng sáng nhất giữa tranh.", q("Q2E.3_A")),
   ("Những ngọn giáo", "Bạn thấy những ngọn giáo vàng nhạt sáng lên trên nền tối.", q("Q2E.3_A")),
   ("Mũ lớn đỏ vàng", "Bạn thấy chiếc mũ đỏ vàng rực nhất.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng sáng tối nhé.", q("Q2E.3_C")),
 ], fb="Ánh sáng trong tranh này phẳng, như những mảng màu được cắt dán.", _light_entry=True),
 "Q2E.3_A": Q("Con ngựa trắng và những ngọn giáo sáng lên trên nền hàng cây sẫm. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Rõ ràng", "Bạn thấy mọi hình đều rõ, dễ đọc.", None),
   ("Như cắt dán", "Bạn thấy chúng như những hình cắt dán.", None),
   ("Mạnh mẽ", "Bạn thấy sáng tối mạnh làm trận đánh dữ dội hơn.", None),
 ], fb="Sáng trên nền tối giúp đọc được từng hình trong đám đông.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Đỏ của mũ, vàng của dây cương, trắng của ngựa nổi lên giữa màu xám nâu. Bạn thấy những màu ấy làm gì?", [
   ("Đánh dấu nhân vật quan trọng", "Bạn thấy màu rực đánh dấu người chỉ huy.", None),
   ("Làm tranh như đồ trang trí", "Bạn thấy chúng làm tranh như một món đồ trang trí.", None),
   ("Tạo nhịp", "Bạn thấy chúng xuất hiện cách quãng, tạo nhịp.", None),
 ], fb="Những điểm màu rực giữ nhịp cho cả bức tranh dài.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Gần như không có bóng đổ trên mặt đất. Bạn thấy điều đó làm gì?", [
   ("Tranh phẳng hơn", "Bạn thấy tranh phẳng như tấm thảm.", None),
   ("Thời gian như ngừng", "Bạn thấy không biết là lúc mấy giờ, như thời gian ngừng.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn dưới chân ngựa nhé.", None),
 ], fb="Có ý kiến cho rằng ba tấm tranh vẽ ba thời điểm trong ngày.", d=q("Q2E.4"),
    **trig("Người dùng hỏi tranh vẽ lúc mấy giờ", "C3")),
 "Q2E.4": Q("Mình đã phóng to góc trái trên màn hình rồi đó: những ngọn giáo dựng chéo trước hàng cây cam lá sẫm. Bạn nghĩ góc ấy thêm gì cho bức tranh?", [
   ("Như một khu rừng giáo", "Bạn thấy giáo dựng như một khu rừng.", None),
   ("Màu cam vui mắt", "Bạn thấy những quả cam thêm màu tươi.", None),
   ("Khung cho trận đánh", "Bạn thấy góc trái như cái khung mở đầu trận đánh.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn góc trên bên trái nhé.", None),
 ], fb="Góc trái là nơi trận đánh bắt đầu, khi kỵ binh vừa tiến vào.", d=b("BRANCH_3A")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Người chỉ huy để lộ mặt, các kỵ sĩ khác đội mũ sắt kín. Bạn thấy sự khác biệt ấy nói gì?",
   "Nếu người chỉ huy cũng đội mũ sắt, bạn nghĩ mình còn nhận ra ông không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Người chỉ huy lao lên phía trước, hai sứ giả phi về phía sau. Bạn thấy hai hướng ấy kể câu chuyện gì?",
   "Nếu không có hai sứ giả, bạn có đoán được quân Florence đang bị áp đảo không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Ngựa chồm lên phía trên, giáo gãy nằm ngay ngắn phía dưới. Bạn thấy hỗn loạn và trật tự gặp nhau thế nào?",
   "Nếu giáo gãy nằm lộn xộn, bạn nghĩ trận đánh có dữ dội hơn không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Mặt đất phẳng như sàn diễn, đồi phía sau dựng như phông nền. Bạn thấy hai phần ấy hợp thành gì?",
   "Nếu mặt đất và đồi nối liền tự nhiên, bạn nghĩ bức tranh còn giống sân khấu không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Vàng còn sáng, bạc đã đen. Bạn thấy thời gian đã đổi màu bức tranh thế nào?",
   "Nếu áo giáp còn sáng bạc, bạn nghĩ con ngựa trắng có còn nổi bật nhất không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Chiếc mũ đỏ nằm ngay nơi những ngọn giáo giao nhau. Bạn thấy vị trí ấy có chủ ý không?",
   "Nếu chiếc mũ màu xám như áo giáp, bạn nghĩ mắt mình sẽ dừng ở đâu trước?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Dữ dội", "Bạn thấy sự dữ dội của một trận đánh.", q("Q3A.2_A")),
   ("Đứng yên, như thời gian ngừng", "Bạn thấy trận đánh như bị dừng lại một khoảnh khắc.", q("Q3A.2_B")),
   ("Hào hùng", "Bạn thấy sự hào hùng của người chỉ huy và kỵ binh.", q("Q3A.2_C")),
   ("Như một trò chơi", "Bạn thấy trận đánh như một trò chơi với ngựa gỗ, lính chì.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: dữ dội mà đứng yên, chết chóc mà lộng lẫy.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự dữ dội hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở những ngọn giáo", "Bạn thấy nó ở những ngọn giáo chĩa vào nhau.", None),
   ("Ở những con ngựa", "Bạn thấy nó ở ngựa chồm lên, đá chân.", None),
   ("Ở người lính ngã", "Bạn thấy nó ở người lính nằm trên đất.", None),
 ], fb="Sự dữ dội được kể bằng đường nét hơn là bằng máu.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Cảm giác đứng yên ấy làm bạn thấy thế nào?", [
   ("Lạ", "Bạn thấy lạ, như xem một bức ảnh chụp đúng lúc.", None),
   ("Bình tĩnh", "Bạn thấy bình tĩnh dù đây là trận đánh.", None),
   ("Như xem tượng", "Bạn thấy như xem một nhóm tượng.", None),
 ], fb="Uccello quan tâm hình khối và phối cảnh hơn chuyển động.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm cảm giác đứng yên rõ hơn. Đó là chi tiết nào?", [
   ("Giáo gãy nằm thẳng hàng", "Bạn chọn những ngọn giáo gãy nằm ngay ngắn.", q("Q3A.4")),
   ("Con ngựa trắng", "Bạn chọn con ngựa trắng như tượng.", q("Q3A.4")),
   ("Mặt đất như sàn diễn", "Bạn chọn mặt đất như sàn diễn; mình cùng nghĩ thêm về trận đánh như một buổi diễn nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự hào hùng ấy làm bạn cảm thấy thế nào?", [
   ("Ngưỡng mộ", "Bạn ngưỡng mộ người chỉ huy dũng cảm.", None),
   ("Hơi nghi ngờ", "Bạn nghi ngờ chiến tranh có đẹp như vậy không.", None),
   ("Thích thú", "Bạn thích không khí như truyện hiệp sĩ.", None),
 ], fb="Bộ tranh được vẽ để tôn vinh một chiến thắng.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Cảm giác trò chơi đến từ đâu, theo bạn?", [
   ("Từ những con ngựa tròn", "Bạn thấy ngựa tròn như ngựa gỗ.", None),
   ("Từ những đường thẳng", "Bạn thấy mọi thứ thẳng hàng như xếp đồ chơi.", None),
   ("Từ màu sắc tươi", "Bạn thấy màu tươi, phẳng như đồ chơi sơn.", None),
 ], fb="Nhiều người thấy trận đánh của Uccello như một trò chơi được sắp đặt.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ góc trái sang góc phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ chờ đợi sang giao tranh", "Bạn thấy từ rừng giáo đứng chờ sang những ngọn giáo chĩa nhau.", None),
   ("Từ sáng sang tối", "Bạn thấy màu sắc đổi từ chỗ sáng sang chỗ sẫm.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải một lần nữa nhé.", None),
 ], fb="Đọc tranh từ trái sang phải là đọc trận đánh như một câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người chỉ huy", "Bạn muốn nhìn lại người chỉ huy, mình cùng quay lại giữa tranh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đứng khi tranh treo cao.", b("BRANCH_3B")),
   ("Chiến tranh như một buổi diễn", "Bạn chọn nhìn trận đánh như một sân khấu.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh trận đánh có thể ghi lại sự thật, cũng có thể tôn vinh một chiến thắng. Theo bạn, bức tranh này làm gì?", [
   ("Ghi lại sự thật", "Bạn thấy bức tranh ghi lại một trận đánh có thật.", None),
   ("Tôn vinh chiến thắng", "Bạn thấy bức tranh tôn vinh chiến thắng của Florence.", None),
   ("Thử nghiệm cách vẽ", "Bạn thấy bức tranh là nơi họa sĩ thử nghiệm phối cảnh.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể làm nhiều điều cùng lúc.", None),
 ], fb="Bộ tranh vừa là kỷ niệm chiến thắng, vừa là bài học phối cảnh.", d=q("Q3A.6"),
    **trig("Người dùng hỏi trận San Romano là gì", "C1")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy một trận đánh lộng lẫy.", None),
   ("Có lẽ khác", "Bạn nghĩ người thích lịch sử và người thích hội họa sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người thích ngựa, người thích giáo, người thích đồi phía sau.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh được làm để treo cao trên tường một căn phòng, người xem đứng dưới nhìn lên. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người lính bộ binh", "Bạn thấy mình như người lính đứng dưới nhìn kỵ binh.", q("Q3B.2_A")),
   ("Như khách trong cung điện", "Bạn thấy mình như khách trong cung điện Medici ngắm tranh.", q("Q3B.2_B")),
   ("Như người xem kịch", "Bạn thấy mình như khán giả dưới sân khấu.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người lính đứng dưới, ngước nhìn kỵ binh lao qua, bạn cảm thấy thế nào?", [
   ("Sợ hãi", "Bạn thấy sợ trước những con ngựa lớn.", None),
   ("Phấn khích", "Bạn thấy phấn khích như đang ở giữa trận.", None),
   ("Nhỏ bé", "Bạn thấy mình nhỏ bé giữa kỵ binh.", None),
 ], fb="Đặt mình vào bức tranh là cách bước vào trận đánh.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Là khách trong cung điện, ngắm ba tấm tranh trên ba bức tường, bạn thấy căn phòng thế nào?", [
   ("Như được bao quanh bởi trận đánh", "Bạn thấy mình như đứng giữa trận đánh.", None),
   ("Lộng lẫy", "Bạn thấy căn phòng lộng lẫy với vàng bạc lấp lánh.", None),
   ("Hơi ngợp", "Bạn thấy ba bức tranh lớn hơi ngợp.", None),
 ], fb="Lorenzo de' Medici đã gom cả ba tấm về cung điện của mình.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về Medici và ba tấm tranh", "C2")),
 "Q3B.2_C": Q("Là khán giả dưới sân khấu, bạn thấy trận đánh giống một vở kịch ở điểm nào?", [
   ("Mặt đất như sàn diễn", "Bạn thấy mặt đất phẳng như sàn sân khấu.", None),
   ("Đồi như phông nền", "Bạn thấy đồi phía sau như phông vẽ.", None),
   ("Diễn viên chính ở giữa", "Bạn thấy người chỉ huy như diễn viên chính.", None),
 ], fb="Nhiều người thấy trận đánh của Uccello như một màn kịch.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một kỵ sĩ đội mũ sắt có thể nói một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Nóng quá trong mũ sắt", "Bạn nghe anh than nóng trong bộ giáp.", None),
   ("Theo ngài chỉ huy", "Bạn nghe anh nói sẽ theo ngài chỉ huy.", None),
   ("Mình không đoán được", "Một chiếc mũ sắt kín mặt thì khó đoán lời, có lẽ anh để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh được treo thấp, ngang tầm mắt bạn. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Phối cảnh trông lạ hơn", "Bạn nghĩ những chỗ phối cảnh sẽ trông sai.", None),
   ("Gần gũi hơn", "Bạn thấy trận đánh gần gũi hơn, như đứng cạnh.", None),
   ("Bớt hùng vĩ", "Bạn thấy kỵ binh sẽ bớt hùng vĩ.", None),
 ], fb="Phối cảnh được tính cho tranh treo cao, nên xem ngang tầm mắt sẽ thấy nhiều chỗ lạ.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi vì sao phối cảnh trông lạ", "C8")),
}

B3C = {
 "Q3C.1": Q("Mặt đất như sàn diễn, đồi như phông nền, người chỉ huy như diễn viên chính. Bạn thấy bức tranh kể chiến tranh như thế nào?", [
   ("Như một buổi lễ", "Bạn thấy chiến tranh như một buổi lễ trang trọng.", q("Q3C.2_A")),
   ("Như một trò chơi", "Bạn thấy chiến tranh như một trò chơi được sắp đặt.", q("Q3C.2_B")),
   ("Như một câu chuyện anh hùng", "Bạn thấy chiến tranh như truyện về người anh hùng.", q("Q3C.2_C")),
 ], fb="Trận đánh được dàn dựng như một màn kịch.",
    **trig("Người dùng hỏi vì sao trận đánh như sân khấu", "C7")),
 "Q3C.2_A": Q("Nhớ lại một buổi diễu hành hay một vở diễn về lịch sử mà bạn từng xem. Bức tranh có giống buổi diễn ấy không?", [
   ("Có, rất giống", "Bạn nhận ra: lịch sử khi được diễn lại thường đẹp và gọn hơn.", None),
   ("Không, mình chưa xem", "Bạn chưa xem, nhưng bức tranh như một vở diễn đầu tiên.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngựa như ngựa gỗ, giáo như que xếp, người như lính chì. Bạn thấy cách vẽ ấy làm chiến tranh nhẹ đi hay nặng thêm?", [
   ("Nhẹ đi", "Bạn thấy chiến tranh nhẹ đi, như trò chơi.", None),
   ("Nặng thêm", "Bạn thấy chính vẻ đồ chơi làm cái chết thêm lạnh lùng.", None),
   ("Không đổi", "Bạn thấy đó chỉ là phong cách vẽ.", None),
 ], fb="Cách vẽ có thể đổi cả cảm giác về một sự kiện.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Niccolò dẫn đầu, sứ giả đi cầu viện, kỵ binh lao lên. Bạn thấy câu chuyện anh hùng ấy hấp dẫn không?", [
   ("Hấp dẫn", "Bạn thấy như truyện hiệp sĩ.", None),
   ("Một chiều", "Bạn thấy chỉ có phía Florence được kể.", None),
   ("Mình muốn biết kết quả trận", "Bạn muốn biết trận đánh kết thúc thế nào.", None),
 ], fb="Bộ tranh được vẽ ở Florence, nên người hùng là người Florence.", d=q("Q3C.6"),
    **trig("Người dùng hỏi ba tấm tranh kể trận đánh theo thứ tự nào", "C3")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như một màn kịch. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc trận đánh như một buổi diễn. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nhìn như sân khấu, những chỗ lạ trở nên hợp lý.", b("BRANCH_3E")),
   ("Mình thấy nó thú vị hơn", "Bạn thấy trận đánh thú vị hơn, như một vở kịch cổ.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại mặt đất", "Bạn muốn nhìn lại mặt đất, mình cùng quay về giáo gãy nhé.", b("BRANCH_2C")),
 ], fb="Đọc tranh như sân khấu thường làm nó đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Trận San Romano là gì?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Ba tấm tranh nay ở đâu?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Người chỉ huy là ai?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Vì sao giáo gãy thẳng hàng?", "", q("Q3D.2_D"), {"context": ["C6", "C7"]}),
   ("Tranh treo ở đâu?", "", q("Q3D.2_E"), {"context": ["C8"]}),
   ("Vì sao áo giáp màu đen?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Bức tranh trong phim ảnh?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Trận San Romano năm 1432 là trận giữa quân Florence và quân Siena, được vẽ thành ba tấm tranh dài hơn 3 mét. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, như một trang sử", "Bạn thấy bức tranh như một trang sử vẽ.", S4),
   ("Mình tò mò hai tấm kia", "Bạn tò mò hai tấm ở Florence và Paris trông thế nào.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết bối cảnh lịch sử giúp mình đọc tranh rõ hơn."),
 "Q3D.2_B": Q("Lorenzo de' Medici từng ép mang cả ba tấm về cung điện mình; nay chúng ở London, Florence và Paris. Bạn thấy chuyện ấy thế nào?", [
   ("Tiếc vì bị chia ra", "Bạn tiếc vì bộ tranh không còn ở cùng nhau.", S4),
   ("Thú vị", "Bạn thấy thú vị khi một bộ tranh đi qua nhiều nơi.", S4),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Số phận một bộ tranh cũng là một phần lịch sử của nó."),
 "Q3D.2_C": Q("Niccolò da Tolentino nổi tiếng liều lĩnh, không đội mũ sắt, và gửi sứ giả đi cầu viện. Bạn có muốn nhìn lại ông không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về người chỉ huy nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm về nhân vật giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_D": Q("Giáo gãy và người lính ngã được xếp theo đường phối cảnh; phong cảnh dựng đứng như tấm thảm. Bạn có muốn nhìn lại mặt đất không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về mặt đất chiến trường nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Phối cảnh là niềm say mê lớn nhất của Uccello."),
 "Q3D.2_E": Q("Ba tấm tranh được treo cao trên ba bức tường, phối cảnh tính cho người đứng dưới nhìn lên. Bạn thấy điều đó giải thích được gì?", [
   ("Những chỗ phối cảnh lạ", "Bạn thấy nó giải thích những chỗ trông 'sai'.", S4),
   ("Vẻ hùng vĩ", "Bạn thấy nó giải thích vẻ hùng vĩ của kỵ binh.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Vị trí treo tranh là một phần của thiết kế bức tranh."),
 "Q3D.2_F": Q("Áo giáp từng phủ lá bạc sáng lóa, nay đã xỉn đen; vàng trên dây cương vẫn sáng. Bạn thấy điều đó thế nào?", [
   ("Tiếc", "Bạn tiếc ánh bạc đã mất.", None),
   ("Thú vị", "Bạn thấy thú vị khi biết bức tranh từng khác hẳn.", None),
   ("Mình muốn thấy bản phục dựng", "Bạn muốn xem bức tranh được phục dựng màu bạc.", None),
 ], fb="Thời gian cũng là một 'họa sĩ' của bức tranh.", d=S4),
 "Q3D.2_G": Q("Bức tranh xuất hiện trong phim tài liệu BBC, phim The Borgias, phim A Room with a View. Theo bạn, vì sao người làm phim thích nó?", [
   ("Vì nó rất 'điện ảnh'", "Bạn thấy trận đánh như một cảnh phim.", S4),
   ("Vì nó tạo không khí thời Phục Hưng", "Bạn thấy nó gợi ngay không khí thời ấy.", S4),
   ("Vì nó đẹp và lạ", "Bạn thấy nó vừa đẹp vừa lạ, dễ nhớ.", S4),
 ], fb="Một bức tranh được dùng lại nhiều lần thường có sức gợi rất mạnh."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác trong trận đánh để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người lính ngã", "Bạn nhìn từ người lính nằm dưới đất: trận đánh không còn lộng lẫy.", None),
   ("Qua mắt một sứ giả", "Bạn nhìn từ sứ giả: phải phi thật nhanh, kẻo không kịp.", None),
   ("Qua mắt một con ngựa", "Bạn nhìn từ một con ngựa: tiếng ồn, giáo nhọn, người nặng trên lưng.", None),
   ("Qua mắt quân Siena", "Bạn nhìn từ phía đối thủ: một trận đánh khác hẳn.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một trận đánh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước trận đánh đứng yên ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Niccolò da Tolentino với chiếc mũ lớn đỏ vàng, không đội mũ sắt.",
  "Bạn đã để ý dây cương đính vàng còn sáng và áo giáp bạc đã xỉn đen.",
  "Bạn nhớ những ngọn giáo gãy và người lính ngã nằm thẳng hàng theo phối cảnh.",
  "Bạn đã tìm thấy hai sứ giả nhỏ phi lên đồi ruộng dựng đứng phía sau.",
  "Bạn nhớ rừng giáo bên trái và cả trận đánh như một sân khấu treo cao.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
