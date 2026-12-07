"""Kịch bản Socratic: Thần Vệ Nữ xứ Urbino (Titian). Chạy: python content/paintings/venus-of-urbino/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Venus of Urbino"
BRIEF = {
 "title_vi": "Thần Vệ Nữ xứ Urbino", "artist_vi": "Titian", "painting_type": "figure",
 "figure_terms": "người phụ nữ, hai người hầu và con chó nhỏ",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người phụ nữ trên giường", "short": "Người phụ nữ",
   "keywords": ["người phụ nữ", "vệ nữ", "ánh mắt", "gương mặt", "mái tóc", "tư thế", "nhìn thẳng", "cô ấy"]},
  {"id": "BRANCH_2B", "title": "Bó hoa hồng và đồ trang sức", "short": "Bó hoa và trang sức",
   "keywords": ["hoa hồng", "bó hoa", "vòng tay", "khuyên tai", "ngọc trai", "trang sức", "bàn tay"]},
  {"id": "BRANCH_2C", "title": "Hai người hầu và chiếc rương", "short": "Hai người hầu",
   "keywords": ["người hầu", "chiếc rương", "cassone", "căn phòng phía sau", "quần áo", "người quỳ", "áo đỏ"]},
  {"id": "BRANCH_2D", "title": "Con chó nhỏ cuối giường", "short": "Con chó nhỏ",
   "keywords": ["con chó", "chó nhỏ", "cuối giường", "ngủ", "cuộn tròn", "chung thủy"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự bình thản, tự tin và riêng tư của căn phòng"},
                 "BRANCH_3B": {"title": "Ánh mắt và người xem", "focus": "người phụ nữ nhìn thẳng ra, người xem như vừa bước vào phòng"},
                 "BRANCH_3C": {"title": "Hai không gian trong một căn phòng", "focus": "phía trước riêng tư, phía sau công việc thường ngày"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "uffizi", "florence", "titian"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Titian, họa sĩ thành Venice, vẽ bức tranh bằng sơn dầu trên vải. Ông bắt đầu khoảng năm 1532 hoặc 1534, có lẽ xong năm 1534, nhưng đến năm 1538 tranh mới được bán. Ngày nay tranh ở Phòng trưng bày Uffizi, Florence. Tên khác của tranh là 'Thần Vệ Nữ nằm'."},
  {"code": "C2", "topic": "Vì sao gọi là 'xứ Urbino'", "source": W, "keywords": ["urbino", "tên tranh", "người mua", "guidobaldo", "công tước"],
   "trigger_condition": "Hỏi vì sao tranh tên là Urbino, ai mua tranh",
   "content": "Tháng Giêng năm 1538, Guidobaldo della Rovere, con trai Công tước Urbino, tới xưởng Titian để được vẽ chân dung và rất muốn mua bức tranh này; vài tháng sau ông mua được. Trong thư, ông gọi nó đơn giản là 'người phụ nữ khỏa thân' và lo Titian bán cho người khác. Cũng năm ấy cha ông mất, ông thừa kế Công quốc Urbino, nên bức tranh mang tên 'Thần Vệ Nữ xứ Urbino'."},
  {"code": "C3", "topic": "Ai đặt vẽ bức tranh", "source": W, "certainty": "contested", "keywords": ["đặt vẽ", "ippolito", "hồng y", "ai đặt"],
   "trigger_condition": "Hỏi ai đặt vẽ bức tranh, vẽ cho ai",
   "content": "Không ai chắc bức tranh được vẽ cho ai. Có thể ban đầu Titian vẽ cho hồng y trẻ Ippolito de' Medici: cuối năm 1534 Titian viết thư nói đang vẽ một bức tranh người phụ nữ cho ông. Ippolito mất năm 1535, có lẽ chưa từng thấy bức tranh, và tranh vẫn nằm ở xưởng Titian. Một khả năng khác là chính Guidobaldo đặt vẽ."},
  {"code": "C4", "topic": "Tư thế lấy từ một bức tranh trước", "source": W, "keywords": ["giorgione", "dresden", "tư thế", "bắt chước", "giống bức nào"],
   "trigger_condition": "Hỏi tư thế nằm lấy từ đâu, có giống bức nào không",
   "content": "Tư thế nằm của người phụ nữ lấy từ bức 'Thần Vệ Nữ ngủ' ở Dresden (khoảng 1510–1511), thường được cho là của Giorgione, phần phong cảnh do Titian vẽ nốt. Ở bức ấy, Vệ Nữ nhắm mắt ngủ giữa thiên nhiên. Titian đưa người phụ nữ vào trong nhà và cho cô mở mắt, nhìn thẳng người xem."},
  {"code": "C5", "topic": "Những gì được vẽ trong tranh", "source": W, "keywords": ["hoa hồng", "con chó", "người hầu", "rương", "mô tả"],
   "trigger_condition": "Hỏi trong tranh có những gì, bó hoa, con chó, người hầu",
   "content": "Người phụ nữ nhìn thẳng người xem, không hề ngượng ngùng. Tay phải cô cầm một bó hoa hồng nhỏ. Gần đó là một con chó nhỏ, thường được xem là biểu tượng của lòng chung thủy. Ở một không gian khác phía sau, hai người hầu đang lục tìm trong một chiếc rương cassone, nơi người ta thường cất quần áo."},
  {"code": "C6", "topic": "Căn phòng được vẽ kỹ", "source": W, "keywords": ["căn phòng", "nội thất", "cung điện", "phía sau", "chi tiết"],
   "trigger_condition": "Hỏi về căn phòng, khung cảnh phía sau",
   "content": "Khung cảnh là một căn phòng sang trọng trong cung điện thời Phục Hưng. Việc vẽ nội thất kỹ lưỡng như vậy là điều hiếm, có lẽ là duy nhất, trong tranh của Titian."},
  {"code": "C7", "topic": "Bức tranh và hôn nhân", "source": W, "certainty": "contested", "keywords": ["hôn nhân", "đám cưới", "đồ cưới", "cô dâu", "người chồng"],
   "trigger_condition": "Hỏi bức tranh có liên quan đến đám cưới, hôn nhân không",
   "content": "Một nhóm nhà nghiên cứu cho rằng bức tranh mừng một cuộc hôn nhân. Chiếc rương cassone là nơi cất đồ cưới mà nhà chồng tặng cô dâu. Một con chó giống hệt xuất hiện trong chân dung mẹ của Guidobaldo do Titian vẽ, nên có người cho rằng nó đánh dấu đây là nhà della Rovere; con chó nằm yên, như thể người bước vào là chồng của người phụ nữ."},
  {"code": "C8", "topic": "Người phụ nữ là ai", "source": W, "certainty": "contested", "keywords": ["là ai", "người mẫu", "nữ thần", "thần vệ nữ", "venus", "có thật không"],
   "trigger_condition": "Hỏi người phụ nữ là ai, có phải nữ thần Vệ Nữ không",
   "content": "Theo truyền thống người ta gọi cô là nữ thần Vệ Nữ, nhưng trong tranh không có dấu hiệu nào của thần thoại. Không ai biết chắc người mẫu là ai: có ý kiến cho là một phụ nữ nổi tiếng ở Venice thời ấy, có ý kiến gắn bức tranh với hôn nhân của người mua. Nhà nghiên cứu Charles Hope cho rằng đây chỉ đơn giản là hình một người phụ nữ đẹp trên giường, không mang ẩn ý cổ điển hay ngụ ngôn nào."},
  {"code": "C9", "topic": "Cột đá bên cửa sổ", "source": W, "certainty": "contested", "keywords": ["cửa sổ", "cột đá", "chậu cây", "colonna", "bầu trời"],
   "trigger_condition": "Hỏi về ô cửa sổ, cột đá phía sau",
   "content": "Gần đây, nhà nghiên cứu Józef Grabski đưa ra giả thuyết: cột đá cổ điển trước hàng cây ở ô cửa bên phải gợi tới huy hiệu dòng họ Colonna (colonna nghĩa là 'cột'). Theo ông, tranh nói về tình yêu giữa nữ thi sĩ Vittoria Colonna và người chồng đã mất. Đây chỉ là một giả thuyết."},
  {"code": "C10", "topic": "Hành trình của bức tranh", "source": W, "keywords": ["pesaro", "medici", "đến uffizi", "năm 1736", "hành trình"],
   "trigger_condition": "Hỏi bức tranh đã đi qua những đâu",
   "content": "Bức tranh chủ yếu được giữ ở Pesaro, treo trong Villa Imperiale của nhà della Rovere. Đầu những năm 1630, người thừa kế cuối cùng của dòng họ là Vittoria della Rovere kết hôn với Đại công tước Tuscany Ferdinando II de' Medici, và tranh theo bà về bộ sưu tập nhà Medici ở Florence. Năm 1736 tranh chuyển về Uffizi và ở đó tới nay, chỉ rời đi khi được cho mượn triển lãm."},
  {"code": "C11", "topic": "Ảnh hưởng về sau", "source": W, "keywords": ["manet", "olympia", "mark twain", "nổi tiếng", "ảnh hưởng"],
   "trigger_condition": "Hỏi bức tranh nổi tiếng thế nào, ảnh hưởng đến ai",
   "content": "Bức tranh là một trong những nguồn cảm hứng cho bức 'Olympia' (1863) của Édouard Manet, nơi người mẫu Victorine Meurent thế chỗ Vệ Nữ. Nhà văn Mark Twain năm 1880 chê bức tranh rất gay gắt, nhưng với giọng hài hước để chỉ ra rằng hội họa được phép nhiều điều mà văn chương thời ông thì không. Bức tranh nổi tiếng từ lâu: trong bức tranh vẽ phòng Tribuna của Uffizi những năm 1770, Johan Zoffany đặt nó ngay hàng đầu."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Người phụ nữ trong tranh là ai?",
                     "Con chó nhỏ có ý nghĩa gì?", "Vì sao tranh tên là Vệ Nữ xứ Urbino?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: người phụ nữ nằm trên tấm nệm đỏ phủ khăn trắng, con chó nhỏ cuối giường, và căn phòng phía sau. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Bình thản, thư thái", "Bạn cảm được sự thư thái: người phụ nữ nằm nghỉ, con chó ngủ, không ai vội vàng.", q("Q1.1_A")),
   ("Tự tin", "Bạn để ý sự tự tin: cô nhìn thẳng ra, không né tránh ánh mắt người xem.", q("Q1.1_B")),
   ("Hơi ngại ngùng", "Bạn thấy hơi ngại: như mình vừa bước nhầm vào một căn phòng riêng.", q("Q1.1_C")),
   ("Sang trọng", "Bạn thấy sự sang trọng: nệm đỏ, khăn trắng, tấm rèm, căn phòng như trong cung điện.", q("Q1.1_D")),
   ("Ấm áp", "Bạn thấy hơi ấm: màu da ấm, màu nệm đỏ, ánh sáng dịu phủ lên người.", q("Q1.1_E")),
   ("Tò mò", "Bạn thấy tò mò: cô là ai, những người phía sau đang tìm gì?", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự thư thái trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Dáng nằm thả lỏng", "Bạn thấy sự thư thái ở dáng nằm: đầu tựa gối, người duỗi dài trên giường.", b("BRANCH_2A")),
   ("Con chó đang ngủ", "Bạn để ý con chó nhỏ cuộn tròn ngủ say ở cuối giường.", b("BRANCH_2D")),
   ("Bó hoa hồng nhỏ", "Bạn để ý bàn tay hờ hững cầm mấy bông hồng, không nắm chặt.", b("BRANCH_2B")),
   ("Ánh sáng dịu", "Bạn thấy sự thư thái trong ánh sáng dịu phủ lên người và tấm khăn trắng.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự thư thái ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự tự tin thường hiện qua ánh mắt và dáng người. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ánh mắt nhìn thẳng", "Bạn thấy sự tự tin ở ánh mắt nhìn thẳng ra, không né tránh.", b("BRANCH_2A")),
   ("Gương mặt bình thản", "Bạn thấy gương mặt bình thản, khẽ mỉm cười, không chút ngượng ngùng.", b("BRANCH_2A")),
   ("Chiếc vòng tay", "Bạn để ý chiếc vòng tay và khuyên tai ngọc trai, như của một người quen sống sang trọng.", b("BRANCH_2B")),
   ("Cách cô chiếm nửa bức tranh", "Bạn thấy cô chiếm trọn nửa trước bức tranh, nổi bật trên nền tối.", b("BRANCH_2E")),
 ], fb="Mình cùng đi tìm nơi sự tự tin ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác ngại ngùng thường đến khi mình thấy mình đang ở một nơi riêng tư. Bạn thấy điều đó rõ nhất ở đâu?", [
   ("Ánh mắt nhìn thẳng", "Bạn thấy ngại vì ánh mắt cô nhìn thẳng ra, như vừa bắt gặp mình.", b("BRANCH_2A")),
   ("Người hầu quỳ bên rương", "Bạn thấy phía sau có người hầu bận rộn, như mình đang ở giữa sinh hoạt của một gia đình.", b("BRANCH_2C")),
   ("Con chó đang ngủ", "Bạn để ý con chó vẫn ngủ say, không sủa, như thể người bước vào là người quen.", b("BRANCH_2D")),
   ("Tấm rèm tối", "Bạn để ý tấm rèm tối sau lưng cô, như ngăn góc giường riêng với phần còn lại của căn phòng.", b("BRANCH_2E"), CL),
 ], fb="Cảm giác ngại có thể là chìa khoá để hiểu vị trí của người xem.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự sang trọng trong tranh hiện ra qua nhiều đồ vật. Bạn thấy nó rõ nhất ở đâu?", [
   ("Chiếc rương chạm trổ", "Bạn để ý chiếc rương gỗ chạm trổ mà hai người hầu đang lục tìm.", b("BRANCH_2C")),
   ("Khuyên tai ngọc trai", "Bạn để ý vòng tay vàng và khuyên tai ngọc trai trên người cô.", b("BRANCH_2B")),
   ("Nệm đỏ và khăn trắng", "Bạn để ý tấm nệm đỏ thẫm và tấm khăn trắng nhăn mềm.", b("BRANCH_2E"), CL),
   ("Sàn gạch và tấm thảm treo", "Bạn để ý căn phòng phía sau với sàn lát gạch, tấm thảm treo tường và ô cửa sổ.", b("BRANCH_2C")),
 ], fb="Mình cùng xem căn phòng giàu có này được vẽ ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Hơi ấm trong tranh đến từ màu sắc và ánh sáng. Bạn thấy nó ở đâu?", [
   ("Làn da sáng", "Bạn thấy hơi ấm ở màu da, sáng và hồng nhẹ trên nền khăn trắng.", b("BRANCH_2A")),
   ("Tấm nệm đỏ", "Bạn thấy tấm nệm đỏ thẫm làm cả nửa dưới bức tranh ấm lên.", b("BRANCH_2E"), CL),
   ("Bó hoa hồng nhỏ", "Bạn để ý bó hoa hồng đỏ nhỏ trong bàn tay cô.", b("BRANCH_2B")),
   ("Con chó đang ngủ", "Bạn thấy hơi ấm ở con chó nhỏ cuộn tròn bên chân cô.", b("BRANCH_2D")),
 ], fb="Mình cùng xem hơi ấm ấy nằm ở đâu trong căn phòng nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Bức tranh gợi nhiều câu hỏi. Bạn muốn bắt đầu tìm hiểu từ đâu?", [
   ("Từ ánh mắt của cô", "Bạn bắt đầu từ ánh mắt nhìn thẳng của người phụ nữ ở tiền cảnh.", b("BRANCH_2A")),
   ("Từ người hầu quỳ bên rương", "Bạn bắt đầu từ hai người hầu phía sau, xem họ đang tìm gì.", b("BRANCH_2C")),
   ("Từ con chó đang ngủ", "Bạn bắt đầu từ con chó nhỏ, chi tiết dễ bị bỏ qua nhất.", b("BRANCH_2D")),
   ("Từ bó hoa hồng nhỏ", "Bạn bắt đầu từ bó hoa trong tay cô, xem nó nói gì.", b("BRANCH_2B")),
 ], fb="Mình cùng lần theo từng câu hỏi nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người phụ nữ trên giường", "Bạn chọn người phụ nữ, mình cùng nhìn gương mặt và ánh mắt cô nhé.", b("BRANCH_2A")),
   ("Bó hoa và trang sức", "Bạn chọn bàn tay cầm hoa, mình cùng nhìn bó hồng và chiếc vòng nhé.", b("BRANCH_2B")),
   ("Hai người hầu", "Bạn chọn căn phòng phía sau, mình cùng nhìn hai người hầu bên chiếc rương nhé.", b("BRANCH_2C")),
   ("Con chó nhỏ", "Bạn chọn góc cuối giường, mình cùng nhìn con chó đang ngủ nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cách bức tranh chia đôi và những mảng màu nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người phụ nữ trên giường nhé. Điều gì ở cô thu hút bạn đầu tiên?", [
   ("Ánh mắt nhìn thẳng", "Bạn để ý ánh mắt: cô nhìn thẳng ra, về phía người đang xem tranh.", q("Q2A.2_A")),
   ("Dáng nằm thả lỏng", "Bạn để ý dáng nằm: người duỗi dài theo chiều ngang, đầu tựa trên hai chiếc gối.", q("Q2A.2_B")),
   ("Mái tóc", "Bạn để ý mái tóc vàng nâu xõa xuống vai, mềm trên nền gối trắng.", q("Q2A.2_C")),
   ("Làn da sáng", "Bạn để ý làn da sáng, nổi bật hẳn trên nền tối phía sau.", q("Q2A.2_C")),
 ], fb="Người phụ nữ chiếm trọn nửa trước bức tranh, nhưng điều mạnh nhất ở cô lại là ánh mắt."),
 "Q2A.2_A": Q("Mình đã phóng to gương mặt người phụ nữ trên màn hình rồi đó: đầu hơi nghiêng trên gối, mắt nhìn thẳng ra phía người xem. Ánh nhìn ấy cho bạn cảm giác gì?", [
   ("Bình thản", "Bạn thấy sự bình thản, cô không ngạc nhiên cũng không vội vàng.", None),
   ("Như đang chờ ai", "Bạn thấy cô như đang chờ một người quen bước vào phòng.", None),
   ("Hơi thách thức", "Bạn thấy một chút thách thức: cô nhìn lại người đang nhìn mình.", None),
   ("Dịu dàng", "Bạn thấy sự dịu dàng, khóe miệng như khẽ mỉm cười.", None),
 ], fb="Một ánh nhìn thẳng ra khiến người xem không còn đứng ngoài bức tranh.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Trong nhiều bức tranh trước đó, người phụ nữ nằm như thế này thường nhắm mắt ngủ. Ở đây cô mở mắt và nhìn ra. Bạn nghĩ điều đó thay đổi gì?", [
   ("Người xem bị phát hiện", "Bạn thấy người xem không thể nhìn lén được nữa, mình đã bị nhìn lại.", None),
   ("Cô trở thành người thật", "Bạn thấy đôi mắt mở làm cô thành một người thật, có suy nghĩ riêng.", None),
   ("Bức tranh như một cuộc gặp", "Bạn thấy bức tranh thành một cuộc gặp gỡ giữa hai người.", None),
 ], fb="Đôi mắt mở là lựa chọn lớn nhất của Titian trong bức tranh này.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi tư thế lấy từ đâu, có giống bức nào", "C4")),
 "Q2A.4_A": Q("Nếu phải đặt cho ánh nhìn ấy một câu nói, bạn chọn câu nào?", [
   ("Bạn đến rồi à", "Bạn nghe cô nói \"bạn đến rồi à\", như chào một người đã hẹn trước.", None),
   ("Tôi biết bạn đang nhìn", "Bạn nghe cô nói \"tôi biết bạn đang nhìn\", bình thản mà chắc chắn.", None),
   ("Cứ tự nhiên", "Bạn nghe cô nói \"cứ tự nhiên\", như mời người xem ở lại.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói ấy có thể đến khi bạn nhìn thêm căn phòng.", None),
 ], fb="Cho ánh nhìn một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3B")),
 "Q2A.2_B": Q("Bạn thử nhìn dáng nằm của cô: thân người duỗi theo chiều ngang, đầu hơi nâng lên trên gối, một chân gác nhẹ lên chân kia. Dáng nằm ấy cho bạn cảm giác gì?", [
   ("Thoải mái", "Bạn thấy một dáng nằm thoải mái, như đang nghỉ trong phòng riêng.", None),
   ("Duyên dáng", "Bạn thấy dáng nằm uốn nhẹ, mềm mại như một đường cong.", None),
   ("Như đang tạo dáng", "Bạn thấy cô như đang tạo dáng cho họa sĩ vẽ.", None),
 ], fb="Dáng nằm này về sau được nhiều họa sĩ học theo.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Dáng nằm này lấy từ một bức tranh trước đó, nơi nữ thần nằm ngủ giữa thiên nhiên. Titian đưa cô vào một căn phòng trong nhà. Bạn thấy thay đổi ấy thế nào?", [
   ("Gần gũi hơn", "Bạn thấy trong nhà thì cô gần gũi hơn, như một người thật chứ không phải nữ thần.", None),
   ("Riêng tư hơn", "Bạn thấy căn phòng làm khung cảnh riêng tư hơn hẳn giữa trời.", None),
   ("Bớt thần thoại", "Bạn thấy bức tranh bớt chất thần thoại, giống một cảnh đời thường.", None),
 ], fb="Đổi khung cảnh có thể đổi cả ý nghĩa của một dáng người.", d=q("Q2A.4_B"),
    **trig("Người dùng hỏi tư thế lấy từ bức nào", "C4")),
 "Q2A.4_B": Q("Tranh được gọi là 'Thần Vệ Nữ', nhưng không có cánh, không có thần Tình yêu, không có dấu hiệu thần thoại nào. Theo bạn, cô là nữ thần hay một người phụ nữ thật?", [
   ("Một người phụ nữ thật", "Bạn thấy cô là một người thật, trong một căn phòng thật.", None),
   ("Một nữ thần", "Bạn vẫn thấy cô như một nữ thần, vì vẻ đẹp và sự bình thản.", None),
   ("Có thể là cả hai", "Bạn thấy cô vừa là một người thật vừa mang vẻ đẹp của nữ thần.", None),
   ("Mình chưa chắc", "Chưa chắc cũng dễ hiểu, chính các nhà nghiên cứu cũng chưa thống nhất.", None),
 ], fb="Câu hỏi 'cô là ai' đã được bàn suốt hàng trăm năm.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi người phụ nữ là ai", "C8")),
 "Q2A.2_C": Q("Làn da sáng và mái tóc vàng nâu của cô nổi hẳn lên trên tấm rèm tối phía sau. Bạn thấy sự tương phản ấy làm gì?", [
   ("Làm cô nổi bật", "Bạn thấy nền tối làm cô sáng lên như đứng dưới ánh đèn.", None),
   ("Làm bức tranh ấm hơn", "Bạn thấy màu da ấm làm cả bức tranh dịu lại.", None),
   ("Tách cô khỏi căn phòng", "Bạn thấy nền tối như tách cô ra khỏi căn phòng phía sau.", None),
 ], fb="Sáng trên nền tối là cách đơn giản để giữ mắt người xem.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu tấm rèm sau lưng cô cũng sáng như căn phòng phía sau, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Cô sẽ bớt nổi bật", "Bạn thấy cô sẽ chìm vào căn phòng, không còn nổi lên như bây giờ.", None),
   ("Mắt sẽ bị kéo ra sau", "Bạn thấy mắt sẽ dễ chạy ra căn phòng phía sau hơn.", None),
   ("Không khác mấy", "Bạn thấy ánh mắt cô vẫn đủ giữ người xem lại.", None),
 ], fb="Thay đổi một mảng màu là cách hay để thấy vai trò của nó.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn bàn tay phải của cô, ngay cạnh chiếc gối nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Bó hoa hồng nhỏ", "Bạn để ý bó hoa hồng nhỏ trong lòng bàn tay.", q("Q2B.2_A")),
   ("Chiếc vòng tay", "Bạn để ý chiếc vòng tay vàng ôm quanh cổ tay cô.", q("Q2B.2_B")),
   ("Khuyên tai ngọc trai", "Bạn để ý viên ngọc trai nhỏ trên tai cô, sáng lên dưới mái tóc.", q("Q2B.2_B")),
   ("Những cánh hoa rơi", "Bạn để ý vài cánh hoa rơi xuống tấm nệm.", q("Q2B.2_C")),
 ], fb="Những chi tiết nhỏ quanh bàn tay là nơi họa sĩ giấu nhiều điều."),
 "Q2B.2_A": Q("Mình đã phóng to bàn tay cầm hoa trên màn hình rồi đó: mấy bông hồng đỏ thẫm, bàn tay cầm hờ, không nắm chặt. Chi tiết ấy gợi cho bạn điều gì?", [
   ("Sự lãng mạn", "Bạn thấy hoa hồng gợi tình yêu, sự lãng mạn.", None),
   ("Một món quà", "Bạn nghĩ đó là món quà ai vừa tặng cô.", None),
   ("Sự thư thái", "Bạn thấy bàn tay hờ hững cho thấy cô đang rất thư thái.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bó hoa khá nhỏ; bạn thử nhìn thêm màu của nó nhé.", None),
 ], fb="Hoa hồng từ lâu đã gắn với nữ thần Vệ Nữ và với tình yêu.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi về bó hoa hồng", "C5")),
 "Q2B.3_A": Q("Màu đỏ của bó hoa lặp lại ở tấm nệm phía dưới và ở chiếc váy của người hầu phía sau. Bạn thấy những màu đỏ ấy nối với nhau thế nào?", [
   ("Như một sợi chỉ đỏ", "Bạn thấy màu đỏ như sợi chỉ nối người phụ nữ với căn phòng phía sau.", None),
   ("Làm bức tranh ấm lên", "Bạn thấy ba chỗ đỏ làm cả bức tranh ấm hơn.", None),
   ("Mình chưa để ý", "Không sao, bạn thử đếm lần lượt những chỗ có màu đỏ nhé.", None),
 ], fb="Một màu lặp lại giúp các phần xa nhau của tranh liền một khối.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Bạn thử nhìn đồ trang sức của cô: một chiếc vòng vàng trên cổ tay, một viên ngọc trai trên tai. Chúng cho bạn biết gì về cô?", [
   ("Cô giàu có", "Bạn thấy cô là người giàu, quen đeo đồ quý.", None),
   ("Cô đang chuẩn bị cho một dịp", "Bạn nghĩ cô đang chuẩn bị cho một dịp quan trọng.", None),
   ("Chúng làm cô thật hơn", "Bạn thấy đồ trang sức làm cô giống một người thật hơn là nữ thần.", None),
 ], fb="Đồ trang sức là dấu hiệu của một người cụ thể, sống trong một thời cụ thể.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Ngoài vòng tay và khuyên tai, cô không mặc gì. Bạn thấy hai món trang sức nhỏ ấy làm gì cho bức tranh?", [
   ("Làm điểm sáng nhỏ", "Bạn thấy chúng là những điểm sáng nhỏ, làm mắt dừng lại.", None),
   ("Gợi cuộc sống sang trọng", "Bạn thấy chúng gợi một cuộc sống sang trọng trong cung điện.", None),
   ("Mình không thấy đáng để ý", "Bạn thấy chúng chỉ là chi tiết nhỏ, ánh mắt cô vẫn quan trọng hơn.", None),
 ], fb="Những điểm sáng nhỏ giữ nhịp cho cả một mảng lớn.", d=b("BRANCH_3A")),
 "Q2B.2_C": Q("Vài cánh hoa đã rơi khỏi bó hoa, nằm trên tấm nệm. Bạn thấy chi tiết nhỏ ấy gợi gì?", [
   ("Thời gian trôi", "Bạn thấy cánh hoa rơi như nhắc rằng vẻ đẹp nào cũng phai.", None),
   ("Một khoảnh khắc thật", "Bạn thấy cánh hoa rơi làm cảnh như vừa mới xảy ra.", None),
   ("Không có ý gì đặc biệt", "Bạn thấy đó chỉ là chi tiết tự nhiên của một bó hoa.", None),
 ], fb="Những cánh hoa rơi là chi tiết rất dễ bị bỏ qua.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Nếu bàn tay cô cầm một quả táo hay một chiếc gương thay vì bó hoa, bạn nghĩ bức tranh sẽ khác đi ra sao?", [
   ("Ý nghĩa sẽ khác", "Bạn thấy mỗi đồ vật mang một ý riêng, đổi đồ vật là đổi câu chuyện.", None),
   ("Không khí sẽ khác", "Bạn thấy hoa hồng cho không khí dịu dàng, đồ vật khác sẽ khác.", None),
   ("Không khác mấy", "Bạn thấy ánh mắt và dáng nằm vẫn là chính, đồ vật chỉ là phụ.", None),
 ], fb="Thử thay một đồ vật là cách để thấy họa sĩ đã chọn kỹ thế nào.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn vào căn phòng phía sau, nơi có hai người hầu nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Người hầu quỳ bên rương", "Bạn để ý người hầu áo trắng đang quỳ, cúi vào trong chiếc rương.", q("Q2C.2_A")),
   ("Người hầu áo đỏ đứng", "Bạn để ý người hầu áo đỏ đứng, vắt một tấm áo trên vai.", q("Q2C.2_B")),
   ("Chiếc rương chạm trổ", "Bạn để ý chiếc rương gỗ chạm trổ đặt sát tường.", q("Q2C.2_A")),
   ("Sàn gạch và tấm thảm treo", "Bạn để ý sàn gạch kẻ ô và những tấm thảm treo trên tường.", q("Q2C.2_C")),
 ], fb="Căn phòng phía sau là một thế giới khác hẳn góc giường phía trước."),
 "Q2C.2_A": Q("Mình đã phóng to người hầu đang quỳ bên chiếc rương trên màn hình rồi đó: cô cúi đầu, tay lục tìm trong lòng rương. Bạn đoán cô đang tìm gì?", [
   ("Quần áo cho cô chủ", "Bạn đoán cô đang tìm quần áo để cô chủ mặc.", None),
   ("Một món đồ quý", "Bạn đoán cô đang tìm một món đồ quý cất trong rương.", None),
   ("Cô đang cất đồ vào", "Bạn nghĩ cô đang xếp đồ vào chứ không phải lấy ra.", None),
   ("Mình không chắc", "Không chắc cũng không sao, chiếc rương khá tối; mình kể thêm ở câu sau nhé.", None),
 ], fb="Người hầu phía sau làm việc như thể không có ai đang nhìn.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi hai người hầu đang tìm gì", "C5")),
 "Q2C.3_A": Q("Chiếc rương ấy là một cassone: rương gỗ người Ý thời ấy dùng cất quần áo, nhất là đồ cưới của cô dâu. Biết điều đó, bạn thấy căn phòng phía sau thế nào?", [
   ("Như đang chuẩn bị một dịp quan trọng", "Bạn thấy căn phòng như đang chuẩn bị cho một dịp quan trọng.", None),
   ("Như một gia đình thật", "Bạn thấy đây là sinh hoạt của một gia đình thật, có người hầu, có đồ đạc.", None),
   ("Mình vẫn thấy bình thường", "Bạn thấy đó vẫn chỉ là việc thường ngày của người hầu.", None),
 ], fb="Một chiếc rương có thể gợi cả một câu chuyện về gia đình.", d=q("Q2C.4_A"),
    **cond("Người dùng muốn biết tranh có liên quan đến đám cưới không", b("BRANCH_3D"))),
 "Q2C.4_A": Q("Hai người hầu đang bận rộn, còn người phụ nữ phía trước thì nằm yên. Bạn thấy hai nhịp ấy đặt cạnh nhau thế nào?", [
   ("Tĩnh và động", "Bạn thấy phía trước tĩnh lặng, phía sau chuyển động.", None),
   ("Như hai thế giới", "Bạn thấy hai thế giới: một bên riêng tư, một bên công việc.", None),
   ("Như cùng một buổi chiều", "Bạn thấy tất cả cùng một buổi trong ngày, mỗi người một việc.", None),
 ], fb="Đặt hai nhịp sống cạnh nhau làm căn phòng có chiều sâu.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử nhìn người hầu áo đỏ đứng: cô vắt một tấm áo trên vai, nhìn xuống người đang quỳ. Bạn nghĩ cô đang làm gì?", [
   ("Chờ lấy đồ", "Bạn nghĩ cô đang chờ người kia lấy đồ ra.", None),
   ("Chỉ dẫn người kia", "Bạn nghĩ cô đang chỉ người kia tìm đúng món đồ.", None),
   ("Chuẩn bị mặc đồ cho cô chủ", "Bạn nghĩ cô đang cầm sẵn áo để mang lại cho cô chủ.", None),
 ], fb="Hai người hầu như đang trò chuyện mà mình không nghe thấy.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Hai người hầu đều mặc đủ quần áo, còn người phụ nữ phía trước thì không. Bạn thấy sự đối lập ấy thế nào?", [
   ("Làm cô nổi bật hơn", "Bạn thấy sự đối lập làm người phụ nữ nổi bật hơn hẳn.", None),
   ("Như sắp có việc xảy ra", "Bạn thấy như cô sắp được mặc đồ, khoảnh khắc này sắp kết thúc.", None),
   ("Mình không thấy đáng chú ý", "Bạn thấy người hầu chỉ là chi tiết phụ của căn phòng.", None),
 ], fb="Đối lập giữa hai không gian là một nét riêng của bức tranh này.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Căn phòng phía sau có sàn gạch kẻ ô, tấm thảm treo tường, một ô cửa sổ lớn. Bạn thấy căn phòng ấy thế nào?", [
   ("Sang trọng", "Bạn thấy một căn phòng sang trọng của nhà quyền quý.", None),
   ("Rộng và sâu", "Bạn thấy căn phòng rộng, sâu hun hút về phía cửa sổ.", None),
   ("Gọn gàng, ngăn nắp", "Bạn thấy căn phòng gọn gàng, mọi thứ đâu vào đấy.", None),
 ], fb="Titian hiếm khi vẽ nội thất kỹ như trong bức tranh này.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về căn phòng phía sau", "C6")),
 "Q2C.3_C": Q("Những đường kẻ của sàn gạch chạy dần vào sâu, nhỏ lại về phía cửa sổ. Bạn thấy chúng giúp gì cho bức tranh?", [
   ("Tạo chiều sâu", "Bạn thấy sàn gạch làm căn phòng sâu hẳn vào trong.", None),
   ("Dẫn mắt ra cửa sổ", "Bạn thấy những đường kẻ dẫn mắt đi về phía ô cửa sáng.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn sàn nhà từ chân giường ra tới cửa sổ nhé.", None),
 ], fb="Sàn gạch kẻ ô là cách quen thuộc của tranh Phục Hưng để vẽ chiều sâu.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn góc cuối giường, nơi có con chó nhỏ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Con chó đang ngủ", "Bạn để ý con chó cuộn tròn, mắt nhắm, ngủ say.", q("Q2D.2_A")),
   ("Bộ lông sáng màu", "Bạn để ý bộ lông nâu trắng của nó trên nền khăn trắng.", q("Q2D.2_B")),
   ("Vị trí cuối giường", "Bạn để ý nó nằm ngay dưới chân người phụ nữ, cuối tấm nệm.", q("Q2D.2_C")),
 ], fb="Con chó nhỏ là chi tiết dễ bị bỏ qua nhất trên chiếc giường."),
 "Q2D.2_A": Q("Bạn thử nhìn kỹ con chó: nó cuộn tròn, đầu gối lên chân, ngủ say. Chi tiết ấy cho bạn cảm giác gì?", [
   ("Bình yên", "Bạn thấy sự bình yên: không có gì làm con chó phải thức giấc.", None),
   ("Thân quen", "Bạn thấy con chó như một thành viên quen thuộc của căn phòng.", None),
   ("Dễ thương", "Bạn thấy con chó nhỏ rất dễ thương, làm bức tranh dịu đi.", None),
 ], fb="Một con vật đang ngủ nói rằng căn phòng an toàn.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Một con chó canh nhà thường sủa khi có người lạ bước vào. Ở đây nó vẫn ngủ yên. Bạn nghĩ điều đó cho thấy gì về người đang nhìn vào phòng?", [
   ("Đó là người quen", "Bạn nghĩ người nhìn vào là người quen, con chó không cần cảnh giác.", None),
   ("Không ai đáng sợ", "Bạn thấy không có gì đe dọa trong căn phòng này.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, đây là một cách đọc thú vị mà nhiều người đã bàn.", None),
 ], fb="Có người cho rằng con chó nằm yên vì người bước vào là chồng của cô.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi vì sao con chó ngủ yên", "C7")),
 "Q2D.4_A": Q("Trong tranh thời ấy, con chó thường tượng trưng cho lòng chung thủy. Bạn thấy ý nghĩa ấy có hợp với bức tranh không?", [
   ("Rất hợp", "Bạn thấy con chó chung thủy hợp với một căn phòng của gia đình.", None),
   ("Bất ngờ", "Bạn bất ngờ khi một con vật nhỏ lại mang ý nghĩa lớn như vậy.", None),
   ("Mình thấy nó chỉ là con chó", "Bạn thấy nó chỉ là con chó cưng của gia đình, và cách nhìn ấy cũng có lý.", None),
 ], fb="Một biểu tượng chỉ là một cách đọc, không phải cách duy nhất.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi con chó có ý nghĩa gì", "C5")),
 "Q2D.2_B": Q("Bộ lông sáng của con chó gần như hòa vào tấm khăn trắng. Bạn thấy họa sĩ vẽ nó thế nào?", [
   ("Mềm mại", "Bạn thấy bộ lông được vẽ mềm, như có thể chạm vào được.", None),
   ("Khó nhìn ra", "Bạn thấy nó hòa vào khăn trắng, phải nhìn kỹ mới thấy.", None),
   ("Rất thật", "Bạn thấy con chó được vẽ rất thật, như con chó cưng có thật.", None),
 ], fb="Titian vẽ con chó với cùng sự chăm chút như vẽ người.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Một con chó giống hệt thế này xuất hiện trong một bức chân dung khác của Titian, vẽ mẹ của người mua tranh. Bạn nghĩ điều đó gợi gì?", [
   ("Đó là chó của gia đình ấy", "Bạn nghĩ đó là con chó cưng thật của gia đình người mua.", None),
   ("Bức tranh vẽ một ngôi nhà thật", "Bạn thấy con chó như đánh dấu một ngôi nhà có thật.", None),
   ("Titian thích vẽ con chó ấy", "Bạn nghĩ Titian chỉ đơn giản thích con chó nên vẽ lại.", None),
 ], fb="Một con chó lặp lại ở hai bức tranh có thể là manh mối về chủ nhân.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi con chó có trong bức tranh nào khác", "C7")),
 "Q2D.2_C": Q("Con chó nằm ngay dưới chân người phụ nữ, ở góc phải tấm nệm. Bạn thấy vị trí ấy làm gì cho bức tranh?", [
   ("Cân bằng với gương mặt", "Bạn thấy con chó ở đầu này cân bằng với gương mặt cô ở đầu kia.", None),
   ("Khép lại chiếc giường", "Bạn thấy con chó như dấu chấm hết ở cuối chiếc giường.", None),
   ("Nối với căn phòng sau", "Bạn thấy con chó nằm ngay chỗ giáp với căn phòng phía sau.", None),
 ], fb="Một chi tiết nhỏ ở đúng chỗ có thể giữ thăng bằng cho cả bức tranh.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nếu bỏ con chó đi, chỉ còn người phụ nữ trên giường, bạn nghĩ bức tranh mất đi điều gì?", [
   ("Mất sự ấm cúng", "Bạn thấy bức tranh sẽ lạnh hơn, mất đi một sinh vật nhỏ thân quen.", None),
   ("Mất một ý nghĩa", "Bạn thấy bức tranh mất đi biểu tượng của lòng chung thủy.", None),
   ("Không mất nhiều", "Bạn thấy ánh mắt và dáng nằm vẫn đủ giữ cả bức tranh.", None),
 ], fb="Tưởng tượng bỏ một chi tiết là cách để hiểu chi tiết ấy làm gì.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy bức tranh chia làm mấy phần?", [
   ("Hai nửa trái phải", "Bạn thấy một đường dọc chia đôi: nửa trái tối, nửa phải sáng.", None),
   ("Trước và sau", "Bạn thấy góc giường phía trước và căn phòng phía sau.", None),
   ("Một dải ngang", "Bạn thấy chiếc giường như một dải ngang chạy suốt bức tranh.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn mép tấm rèm tối ở giữa tranh nhé.", None),
 ], fb="Bố cục của bức tranh này đơn giản mà rất chắc.", d=q("Q2E.2")),
 "Q2E.2": Q("Mép tấm rèm tối rơi thẳng xuống ngay giữa tranh, đúng chỗ bàn tay trái của người phụ nữ. Bạn thấy đường dọc ấy làm gì?", [
   ("Chia không gian riêng và chung", "Bạn thấy đường dọc tách góc riêng tư với căn phòng chung.", None),
   ("Kéo mắt vào giữa", "Bạn thấy đường dọc kéo mắt vào chính giữa bức tranh.", None),
   ("Làm bức tranh cân bằng", "Bạn thấy hai nửa sáng tối cân nhau, giữ thăng bằng cho bức tranh.", None),
 ], fb="Một đường dọc đơn giản có thể sắp xếp cả không gian.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che nửa trái bức tranh, chỉ nhìn căn phòng phía sau. Khi không có người phụ nữ, bạn thấy căn phòng giống gì?", [
   ("Một cảnh đời thường", "Bạn thấy một cảnh đời thường: người hầu lục đồ trong một căn phòng.", None),
   ("Một bức tranh nội thất", "Bạn thấy một bức tranh nội thất riêng, đủ đẹp để đứng một mình.", None),
   ("Thiếu nhân vật chính", "Bạn thấy căn phòng như sân khấu thiếu nhân vật chính.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Tách một nửa tranh ra giúp thấy hai nửa cần nhau thế nào.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Trên người phụ nữ", "Bạn thấy ánh sáng tập trung trên người cô, sáng nhất bức tranh.", q("Q2E.3_A")),
   ("Tấm khăn trắng", "Bạn thấy tấm khăn trắng nhăn mềm sáng lên dưới người cô.", q("Q2E.3_A")),
   ("Ô cửa sổ phía sau", "Bạn thấy ô cửa sổ là chỗ sáng của căn phòng phía sau.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng trong tranh này đặt người phụ nữ lên trước tiên.", _light_entry=True),
 "Q2E.3_A": Q("Người phụ nữ và tấm khăn trắng sáng lên trên nền tấm rèm gần như đen. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Như dưới ánh đèn", "Bạn thấy cô như được chiếu đèn trên sân khấu.", None),
   ("Mềm mại", "Bạn thấy ánh sáng dịu làm da và vải trông mềm mại.", None),
   ("Riêng tư", "Bạn thấy nền tối như bao quanh cô, tạo một góc riêng.", None),
 ], fb="Tương phản sáng tối giúp người xem biết nhìn vào đâu trước.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Phía dưới là tấm nệm đỏ thẫm, phía trên là tấm khăn trắng, phía sau là chiếc váy đỏ của người hầu. Bạn thấy những màu ấy làm gì?", [
   ("Làm bức tranh ấm", "Bạn thấy màu đỏ làm bức tranh ấm và giàu sang.", None),
   ("Nối trước và sau", "Bạn thấy màu đỏ lặp lại nối góc giường với căn phòng phía sau.", None),
   ("Làm da cô sáng hơn", "Bạn thấy màu đỏ và trắng làm màu da cô nổi lên.", None),
 ], fb="Những mảng màu lớn giữ nhịp cho cả bức tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử so nửa trái tối với nửa phải sáng hơn. Bạn thấy hai nửa ấy tạo cảm giác gì?", [
   ("Trong và ngoài", "Bạn thấy nửa trái như bên trong, nửa phải như mở ra bên ngoài.", None),
   ("Gần và xa", "Bạn thấy nửa trái ở gần, nửa phải lùi xa ra sau.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt từ tấm rèm sang ô cửa sổ nhé.", None),
 ], fb="Ánh sáng chia không gian rõ như một bức tường.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to ô cửa sổ phía sau trên màn hình rồi đó: một cột đá, một chậu cây tròn và bầu trời chiều. Bạn nghĩ ô cửa ấy thêm gì cho bức tranh?", [
   ("Mở căn phòng ra bên ngoài", "Bạn thấy ô cửa mở căn phòng kín ra với bầu trời.", None),
   ("Cho biết thời gian trong ngày", "Bạn thấy bầu trời chiều cho biết lúc ấy đã về chiều.", None),
   ("Một chi tiết có ẩn ý", "Bạn nghĩ cột đá hay chậu cây có thể mang một ý nghĩa nào đó.", None),
   ("Mình không nhìn thấy nó", "Không sao, ô cửa khá nhỏ; bạn thử nhìn góc trên giữa bức tranh nhé.", None),
 ], fb="Một ô cửa nhỏ có thể làm cả căn phòng thở được.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về cột đá, ô cửa sổ", "C9")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Người phụ nữ nhìn thẳng ra, còn hai người hầu không hề nhìn lên. Bạn thấy hai cách nhìn ấy nói gì?",
   "Nếu hai người hầu cũng quay ra nhìn người xem, bạn nghĩ cảm giác của bức tranh sẽ đổi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Người phụ nữ thức và nhìn ra, con chó thì ngủ say. Bạn thấy hai điều ấy đặt cạnh nhau thế nào?",
   "Nếu con chó thức dậy và nhìn ra như cô, bạn nghĩ bức tranh sẽ khác đi ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Bó hoa hồng và chiếc rương đồ đều gợi một dịp đặc biệt. Bạn thấy chúng kể chung câu chuyện gì?",
   "Màu đỏ của bó hoa và váy người hầu nối hai không gian. Bạn thấy sợi chỉ màu ấy có ý gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Hoa hồng gợi tình yêu, con chó gợi lòng chung thủy. Bạn thấy hai biểu tượng ấy hợp với nhau thế nào?",
   "Nếu chỉ giữ một trong hai chi tiết ấy, bạn chọn giữ chi tiết nào?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Đường dọc của tấm rèm tách góc giường với căn phòng của người hầu. Bạn thấy hai không gian ấy cần nhau thế nào?",
   "Nếu bỏ đường dọc ấy đi, cả căn phòng sáng đều, bạn nghĩ người phụ nữ có còn nổi bật không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Ánh sáng đặt người phụ nữ lên trước nền tối. Bạn thấy ánh sáng và ánh mắt cô cùng làm gì với người xem?",
   "Nếu cô nằm trong bóng tối, chỉ căn phòng phía sau sáng, bạn nghĩ bức tranh còn giữ được bạn không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Bình thản, thư thái", "Bạn thấy sự thư thái: dáng nằm thả lỏng, con chó ngủ, ánh sáng dịu.", q("Q3A.2_A")),
   ("Tự tin", "Bạn thấy sự tự tin trong ánh mắt nhìn thẳng của cô.", q("Q3A.2_B")),
   ("Riêng tư, hơi ngại", "Bạn thấy mình như đang ở trong một căn phòng riêng không phải của mình.", q("Q3A.2_C")),
   ("Ấm áp, sang trọng", "Bạn thấy màu đỏ, màu da ấm và căn phòng giàu có.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: thư thái phía trước, bận rộn phía sau, một ánh mắt khó đoán.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự thư thái hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở dáng nằm của cô", "Bạn thấy sự thư thái ở dáng nằm duỗi dài, đầu tựa gối.", None),
   ("Ở con chó ngủ", "Bạn thấy sự thư thái ở con chó cuộn tròn ngủ say.", None),
   ("Ở ánh sáng dịu", "Bạn thấy sự thư thái ở ánh sáng mềm phủ lên người và tấm khăn.", None),
 ], fb="Sự thư thái được kể bằng cả người, vật và ánh sáng.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự tự tin ấy làm bạn cảm thấy thế nào khi đứng trước tranh?", [
   ("Tôn trọng cô", "Bạn thấy tôn trọng một người nhìn thẳng ra không ngại ngùng.", None),
   ("Hơi lúng túng", "Bạn thấy hơi lúng túng, như bị nhìn lại.", None),
   ("Gần gũi", "Bạn thấy gần gũi, như được cô chào đón.", None),
 ], fb="Ánh mắt nhìn thẳng là điều khiến bức tranh khác những bức trước nó.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự tự tin ấy rõ hơn. Đó là chi tiết nào?", [
   ("Ánh mắt", "Bạn chọn ánh mắt nhìn thẳng, không né tránh.", q("Q3A.4")),
   ("Gương mặt bình thản", "Bạn chọn gương mặt bình thản, khóe miệng như mỉm cười.", q("Q3A.4")),
   ("Cách cô chiếm nửa bức tranh", "Bạn chọn cách cô chiếm trọn nửa trước; mình cùng nghĩ thêm về chỗ đứng của người xem nhé.", b("BRANCH_3B")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Cảm giác riêng tư ấy làm bạn cảm thấy thế nào?", [
   ("Như một vị khách", "Bạn thấy mình như vị khách vừa được mời vào phòng.", None),
   ("Như người nhìn trộm", "Bạn thấy mình như người nhìn trộm, nhưng ánh mắt cô cho thấy cô đã biết.", None),
   ("Như người trong nhà", "Bạn thấy mình như người trong nhà, con chó chẳng buồn thức dậy.", None),
 ], fb="Cảm giác riêng tư là một phần quan trọng của cách bức tranh chạm vào người xem.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Hơi ấm và vẻ sang trọng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở màu đỏ", "Bạn thấy chúng rõ nhất ở tấm nệm đỏ và váy đỏ của người hầu.", None),
   ("Ở căn phòng phía sau", "Bạn thấy chúng ở căn phòng sàn gạch, thảm treo, rương chạm trổ.", None),
   ("Ở chính người phụ nữ", "Bạn thấy chúng ở làn da ấm và đồ trang sức của cô.", None),
 ], fb="Màu sắc và đồ vật cùng kể về một cuộc sống giàu có.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ góc giường bên trái sang căn phòng bên phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ tĩnh sang động", "Bạn thấy cảm xúc đi từ tĩnh lặng phía trước sang bận rộn phía sau.", None),
   ("Từ riêng tư sang chung", "Bạn thấy cảm xúc đi từ góc riêng tư sang không gian chung của gia đình.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ gương mặt cô sang ô cửa sổ một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc từ trái sang phải là đọc bức tranh như một hành trình.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người phụ nữ", "Bạn muốn nhìn lại người phụ nữ, mình cùng quay lại gương mặt cô nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Ánh mắt và người xem", "Bạn chọn nghĩ về ánh mắt cô và chỗ mình đang đứng.", b("BRANCH_3B")),
   ("Hai không gian trong một căn phòng", "Bạn chọn nhìn góc giường và căn phòng phía sau cùng lúc.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một con người. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một khoảnh khắc riêng tư", "Bạn thấy bức tranh giữ lại khoảnh khắc nghỉ ngơi trong một căn phòng riêng.", None),
   ("Vẻ đẹp của một người", "Bạn thấy bức tranh giữ lại vẻ đẹp và ánh mắt của một người phụ nữ.", None),
   ("Cuộc sống của một gia đình", "Bạn thấy bức tranh giữ lại cả một gia đình: cô chủ, người hầu, con chó, chiếc rương.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6"),
    **trig("Người dùng hỏi người phụ nữ là ai", "C8")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì ánh mắt cô rất rõ.", None),
   ("Có lẽ khác", "Bạn nghĩ người thời Titian và người hôm nay sẽ thấy rất khác nhau.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người thích ánh mắt, người thích con chó, người thích căn phòng.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7"),
    **trig("Người dùng hỏi người xưa nghĩ gì về bức tranh", "C11")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Người phụ nữ nhìn thẳng ra, như thể bạn vừa bước vào căn phòng. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một vị khách được chờ", "Bạn thấy mình như vị khách cô đang chờ.", q("Q3B.2_A")),
   ("Như người vừa bước nhầm phòng", "Bạn thấy mình như người lạc vào một căn phòng riêng.", q("Q3B.2_B")),
   ("Như người chủ của căn phòng", "Bạn thấy mình như chủ nhân căn phòng, con chó chẳng buồn thức.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là vị khách cô đang chờ, bạn nghĩ cô sẽ nói gì đầu tiên?", [
   ("Mời ngồi", "Bạn nghe cô mời bạn ngồi, bình thản như chủ nhà.", None),
   ("Hỏi bạn đi đâu về", "Bạn nghe cô hỏi han, như người đã quen từ lâu.", None),
   ("Cô sẽ không nói gì", "Bạn thấy ánh mắt cô đã nói đủ, không cần lời.", None),
 ], fb="Đặt mình vào câu chuyện là cách bước vào bức tranh.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bước nhầm phòng mà người trong phòng vẫn bình thản nhìn mình, bạn thấy thế nào?", [
   ("Lúng túng", "Bạn thấy lúng túng, muốn lùi ra ngay.", None),
   ("Nhẹ nhõm", "Bạn thấy nhẹ nhõm vì cô không hề tức giận.", None),
   ("Tò mò hơn", "Bạn thấy tò mò hơn: vì sao cô lại bình thản như vậy?", None),
 ], fb="Cảm giác của người xem là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn là chủ căn phòng, bạn nghĩ hai người hầu phía sau đang chuẩn bị gì?", [
   ("Quần áo cho cô ấy", "Bạn nghĩ họ đang lấy quần áo cho người phụ nữ mặc.", None),
   ("Một buổi tiệc", "Bạn nghĩ cả nhà đang chuẩn bị cho một dịp vui.", None),
   ("Chỉ là việc thường ngày", "Bạn thấy đó chỉ là việc dọn dẹp thường ngày.", None),
 ], fb="Có người cho rằng bức tranh được vẽ cho một người chồng.", d=q("Q3B.5"),
    **trig("Người dùng hỏi tranh vẽ cho ai", "C3")),
 "Q3B.2_D": Q("Mình thử tưởng tượng con chó nhỏ thức dậy và nhìn bạn. Bạn nghĩ nó sẽ làm gì?", [
   ("Vẫy đuôi", "Bạn thấy nó vẫy đuôi, như gặp người quen.", None),
   ("Sủa", "Bạn thấy nó sủa lên, vì bạn là người lạ.", None),
   ("Ngủ tiếp", "Bạn thấy nó liếc một cái rồi ngủ tiếp, chẳng bận tâm.", None),
 ], fb="Phản ứng của con chó là một cách đo mình là ai trong căn phòng.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng người phụ nữ quay mặt đi, nhìn ra cửa sổ thay vì nhìn bạn. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mình thành người nhìn trộm", "Bạn thấy mình sẽ thành người nhìn lén, không còn được nhìn lại.", None),
   ("Bức tranh sẽ xa hơn", "Bạn thấy bức tranh sẽ xa cách hơn, như một cảnh mình không thuộc về.", None),
   ("Căn phòng sau sẽ quan trọng hơn", "Bạn thấy mắt sẽ theo cô ra cửa sổ, căn phòng phía sau nổi lên.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Phía trước là góc giường yên tĩnh, phía sau là hai người hầu bận rộn bên chiếc rương. Bạn thấy bức tranh kể câu chuyện gì?", [
   ("Một buổi trong ngày", "Bạn đọc ra một buổi bình thường: người nghỉ, người làm.", q("Q3C.2_A")),
   ("Riêng tư và công việc", "Bạn đọc ra hai thế giới: góc riêng tư và việc nhà.", q("Q3C.2_B")),
   ("Chuẩn bị một dịp đặc biệt", "Bạn đọc ra sự chuẩn bị: chiếc rương đồ, bó hoa, như sắp có một dịp quan trọng.", q("Q3C.2_C")),
 ], fb="Đọc hai không gian cùng lúc là chìa khoá của bức tranh này.",
    **trig("Người dùng hỏi về căn phòng phía sau", "C6")),
 "Q3C.2_A": Q("Nhớ lại một buổi trong nhà bạn: có người nghỉ, có người làm việc. Khung cảnh trong tranh có giống không?", [
   ("Có, rất giống", "Bạn nhận ra: nhà nào cũng có lúc người nghỉ, người bận.", None),
   ("Không, quá sang trọng", "Bạn thấy căn phòng quá sang trọng, khác xa cuộc sống của mình.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Góc giường và căn phòng phía sau như hai thế giới. Bạn thấy chúng cân bằng thế nào?", [
   ("Người phụ nữ nặng hơn", "Bạn thấy cô lớn và sáng hơn, nên nửa trái nặng hơn.", None),
   ("Cân bằng", "Bạn thấy hai nửa cân bằng: một bên lớn mà tĩnh, một bên nhỏ mà động.", None),
   ("Căn phòng sau thú vị hơn", "Bạn thấy căn phòng phía sau có nhiều chuyện hơn để khám phá.", None),
 ], fb="Một bức tranh có thể giữ cả sự tĩnh lặng lẫn nhịp sống.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Một số nhà nghiên cứu cho rằng bức tranh liên quan đến một cuộc hôn nhân: rương đồ cưới, hoa hồng, con chó chung thủy. Bạn thấy cách hiểu ấy thế nào?", [
   ("Rất thuyết phục", "Bạn thấy các chi tiết khớp với nhau, cách hiểu ấy rất có lý.", None),
   ("Có thể, nhưng chưa chắc", "Bạn thấy có lý nhưng vẫn chỉ là một cách đọc.", None),
   ("Mình thích nhìn nó đơn giản hơn", "Bạn thích xem nó chỉ là hình một người phụ nữ đẹp, và có nhà nghiên cứu cũng nghĩ như bạn.", None),
 ], fb="Các nhà nghiên cứu vẫn chưa thống nhất về ý nghĩa của bức tranh.", d=q("Q3C.6"),
    **trig("Người dùng hỏi tranh có liên quan đến hôn nhân không", "C7")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với hai không gian ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như hai không gian trong một căn phòng. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi hai không gian nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó sống động hơn", "Bạn thấy bức tranh sống động hơn, không chỉ là một người nằm nghỉ.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hai người hầu", "Bạn muốn nhìn lại hai người hầu, mình cùng quay vào căn phòng phía sau nhé.", b("BRANCH_2C")),
 ], fb="Đọc tranh như một căn phòng trọn vẹn thường làm nó đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C3"]}),
   ("Vì sao gọi là xứ Urbino?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Tư thế lấy từ đâu?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Người phụ nữ là ai?", "", q("Q3D.2_D"), {"context": ["C8"]}),
   ("Tranh có liên quan đến hôn nhân?", "", q("Q3D.2_E"), {"context": ["C5", "C7"]}),
   ("Cột đá bên cửa sổ?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Bức tranh nổi tiếng thế nào?", "", q("Q3D.2_G"), {"context": ["C10", "C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Có thể Titian bắt đầu vẽ bức tranh cho một hồng y trẻ, nhưng ông mất trước khi nhận tranh. Biết điều ấy, bạn có nhìn bức tranh khác đi không?", [
   ("Có, như một bức tranh lỡ hẹn", "Bạn thấy bức tranh như đã chờ một người không bao giờ tới.", S4),
   ("Mình tò mò ai mới là người đặt", "Bạn tò mò ai thực sự đặt vẽ, một câu hỏi các nhà nghiên cứu vẫn bàn.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững dù được vẽ cho ai.", S4),
 ], fb="Câu chuyện quanh bức tranh có khi bí ẩn như chính bức tranh."),
 "Q3D.2_B": Q("Người mua gọi bức tranh là 'người phụ nữ khỏa thân'; cái tên 'Urbino' đến từ công quốc ông thừa kế cùng năm. Bạn thấy tên gọi ấy thế nào?", [
   ("Hơi bất ngờ", "Bạn bất ngờ vì tên tranh không nói gì về nội dung.", S4),
   ("Rất hợp lý", "Bạn thấy hợp lý: tranh thường được gọi theo nơi hay người sở hữu.", S4),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Tên một bức tranh đôi khi là dấu vết của người từng giữ nó."),
 "Q3D.2_C": Q("Ở bức tranh trước, nữ thần nhắm mắt ngủ giữa thiên nhiên; Titian cho cô mở mắt trong một căn phòng. Bạn có muốn nhìn lại ánh mắt cô không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về gương mặt cô nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="So với bức trước là cách thấy rõ điều mới của bức sau."),
 "Q3D.2_D": Q("Không ai biết chắc người mẫu là ai; có nhà nghiên cứu cho rằng đây chỉ là hình một người phụ nữ đẹp, không có ẩn ý. Bạn nghĩ sao?", [
   ("Mình đồng ý", "Bạn đồng ý: đôi khi một bức tranh đẹp không cần ẩn ý.", S4),
   ("Mình tin có ẩn ý", "Bạn tin những chi tiết như con chó, chiếc rương phải có ý nghĩa.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Không biết người mẫu là ai cũng làm bức tranh thêm bí ẩn."),
 "Q3D.2_E": Q("Chiếc rương cassone cất đồ cưới, con chó tượng trưng cho lòng chung thủy. Bạn có muốn nhìn lại căn phòng phía sau không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay vào căn phòng của hai người hầu nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm thông tin giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_F": Q("Có giả thuyết cho rằng cột đá ở ô cửa gợi tới dòng họ Colonna, nghĩa là 'cột'. Bạn thấy một chi tiết nhỏ như vậy có thể mang ý nghĩa lớn không?", [
   ("Có thể", "Bạn thấy họa sĩ thời ấy hay giấu ý trong chi tiết nhỏ.", None),
   ("Hơi khó tin", "Bạn thấy giả thuyết thú vị nhưng hơi xa.", None),
   ("Mình thích chi tiết ấy dù không có ý", "Bạn thích ô cửa vì nó làm căn phòng thoáng ra, dù có ẩn ý hay không.", None),
 ], fb="Một giả thuyết là lời mời nhìn kỹ hơn, không phải câu trả lời cuối cùng.", d=S4),
 "Q3D.2_G": Q("Bức tranh truyền cảm hứng cho 'Olympia' của Manet hơn ba trăm năm sau. Theo bạn, vì sao nó còn sức hút lâu đến vậy?", [
   ("Vì ánh mắt nhìn thẳng", "Bạn thấy ánh mắt ấy vẫn làm người xem hôm nay phải dừng lại.", S4),
   ("Vì vẻ đẹp của màu sắc", "Bạn thấy màu đỏ, màu da, ánh sáng vẫn đẹp với mọi thời.", S4),
   ("Vì nó gây tranh cãi", "Bạn thấy chính những tranh cãi quanh nó làm nó được nhớ mãi.", S4),
 ], fb="Một bức tranh được bàn mãi thường chạm vào điều chưa có câu trả lời."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác trong căn phòng để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người hầu quỳ", "Bạn nhìn từ người hầu quỳ: hôm nay phải tìm cho ra món đồ cô chủ cần.", None),
   ("Qua mắt người hầu áo đỏ", "Bạn nhìn từ người hầu áo đỏ: đứng chờ, tay cầm áo, mắt dõi theo bạn mình.", None),
   ("Qua mắt con chó", "Bạn nhìn từ con chó: một buổi chiều yên ả, ngủ một giấc thật ngon.", None),
   ("Qua mắt chính Titian", "Bạn nhìn từ họa sĩ: làm sao để ánh mắt ấy giữ được người xem.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một căn phòng khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi gặp ánh mắt ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã gặp ánh mắt nhìn thẳng của người phụ nữ, và tự hỏi cô đang nhìn ai.",
  "Bạn đã dừng ở bàn tay cầm bó hồng nhỏ, với chiếc vòng và vài cánh hoa rơi.",
  "Bạn nhớ hai người hầu bên chiếc rương cassone trong căn phòng phía sau.",
  "Bạn đã để ý con chó nhỏ ngủ say cuối giường, chẳng buồn thức dậy.",
  "Bạn nhớ đường dọc của tấm rèm chia đôi bức tranh, và ô cửa sổ mở ra bầu trời chiều.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
