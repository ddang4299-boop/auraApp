"""Kịch bản Socratic: Cơn bão (La Tempesta) của Giorgione. Chạy: python content/paintings/the-tempest/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Tempest (Giorgione)"
BRIEF = {
 "title_vi": "Cơn bão (La Tempesta)", "artist_vi": "Giorgione", "painting_type": "landscape",
 "figure_terms": "người đàn ông cầm gậy, người phụ nữ và đứa trẻ",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người đàn ông cầm gậy", "short": "Người đàn ông",
   "keywords": ["người đàn ông", "cây gậy", "người lính", "chăn cừu", "áo đỏ", "dáng đứng", "bên trái"]},
  {"id": "BRANCH_2B", "title": "Người phụ nữ và đứa trẻ", "short": "Người mẹ và đứa trẻ",
   "keywords": ["người phụ nữ", "người mẹ", "đứa trẻ", "cho bú", "khăn trắng", "nhìn thẳng", "du mục"]},
  {"id": "BRANCH_2C", "title": "Tia chớp và bầu trời bão", "short": "Tia chớp",
   "keywords": ["tia chớp", "sấm sét", "bão", "mây", "bầu trời", "cơn bão"]},
  {"id": "BRANCH_2D", "title": "Thành phố, cây cầu và con cò", "short": "Thành phố và cây cầu",
   "keywords": ["thành phố", "cây cầu", "ngôi nhà", "dòng sông", "con cò", "mái nhà", "tháp"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự lặng lẽ, chờ đợi và bí ẩn trước cơn bão"},
                 "BRANCH_3B": {"title": "Ai nhìn ai", "focus": "người phụ nữ nhìn ra người xem, người đàn ông nhìn sang nơi khác"},
                 "BRANCH_3C": {"title": "Một câu đố không lời giải", "focus": "nhiều cách hiểu khác nhau về cùng một cảnh"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "giorgione", "vendramin", "accademia"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, cho ai, bức tranh ở đâu",
   "content": "Giorgione, họa sĩ thành Venice, vẽ bức tranh khoảng giữa năm 1506 và 1508, theo đặt hàng của nhà quý tộc Venice Gabriele Vendramin. Ngày nay tranh ở Phòng trưng bày Accademia (Gallerie dell'Accademia), Venice. Dù được bàn luận rất nhiều, ý nghĩa của cảnh vẽ vẫn chưa ai nắm được."},
  {"code": "C2", "topic": "Bức tranh vẽ cảnh gì", "source": W, "certainty": "contested", "keywords": ["vẽ cảnh gì", "ý nghĩa", "câu chuyện", "chạy trốn sang ai cập", "thần thoại"],
   "trigger_condition": "Hỏi bức tranh vẽ cảnh gì, ý nghĩa là gì",
   "content": "Không có tài liệu nào cùng thời giải thích bức tranh, nên không có cách đọc nào là chắc chắn. Có người thấy cảnh Thánh Gia chạy trốn sang Ai Cập; có người thấy một chuyện thần thoại Hy Lạp (như Paris và Oenone, hay Iasion và Demeter) hoặc một tiểu thuyết đồng quê Hy Lạp cổ; có người đọc nó như một ngụ ngôn đạo đức; cũng có người cho rằng Giorgione không định vẽ một chủ đề cụ thể nào."},
  {"code": "C3", "topic": "Cách hiểu Adam và Eva", "source": W, "certainty": "contested", "keywords": ["adam", "eva", "cain", "thiên đường", "settis"],
   "trigger_condition": "Hỏi có phải Adam và Eva không",
   "content": "Theo nhà nghiên cứu người Ý Salvatore Settis, thành phố phía xa là Thiên Đường, hai người là Adam và Eva cùng con trai Cain, còn tia chớp, như trong quan niệm Hy Lạp và Do Thái cổ, tượng trưng cho Thiên Chúa vừa đuổi họ khỏi vườn Địa Đàng. Đây là một trong nhiều giả thuyết."},
  {"code": "C4", "topic": "Người phụ nữ", "source": W, "keywords": ["người phụ nữ", "du mục", "zingara", "cho bú", "tư thế"],
   "trigger_condition": "Hỏi người phụ nữ là ai, tư thế của cô",
   "content": "Bên phải, một người phụ nữ ngồi cho con bú. Ít nhất từ khoảng năm 1530, cô đã được gọi là một người phụ nữ du mục, và ở Ý bức tranh còn có tên 'Người phụ nữ du mục và người lính'. Tư thế của cô khác thường: đứa trẻ không nằm trong lòng mà ở bên cạnh mẹ."},
  {"code": "C5", "topic": "Người đàn ông", "source": W, "certainty": "contested", "keywords": ["người đàn ông", "người lính", "chăn cừu", "cây gậy", "là ai"],
   "trigger_condition": "Hỏi người đàn ông là ai",
   "content": "Bên trái, một người đàn ông, có thể là người lính, cầm một cây gậy dài hoặc ngọn giáo, đứng theo dáng contrapposto (dồn sức lên một chân). Anh mỉm cười và liếc sang trái, dường như không nhìn người phụ nữ. Các nhà nghiên cứu đã gọi anh là người lính, người chăn cừu, người du mục, hoặc thành viên một hội những chàng trai chưa vợ."},
  {"code": "C6", "topic": "Điều X-quang tiết lộ", "source": W, "keywords": ["x-quang", "vẽ lại", "ban đầu", "bên dưới lớp sơn"],
   "trigger_condition": "Hỏi bức tranh có bị vẽ lại không, X-quang",
   "content": "Ảnh X-quang cho thấy ở chỗ người đàn ông, ban đầu Giorgione đã vẽ một người phụ nữ khỏa thân khác, rồi vẽ đè lên."},
  {"code": "C7", "topic": "Con cò trên mái nhà", "source": W, "keywords": ["con cò", "con chim", "mái nhà", "chim trắng"],
   "trigger_condition": "Hỏi về con chim trên mái nhà",
   "content": "Trên mái ngôi nhà bên phải có một con cò. Cò đôi khi tượng trưng cho tình thương của cha mẹ dành cho con cái."},
  {"code": "C8", "topic": "Phong cảnh và không khí", "source": W, "keywords": ["phong cảnh", "màu", "xanh", "không khí", "im lặng", "ánh sáng"],
   "trigger_condition": "Hỏi về phong cảnh, màu sắc, không khí",
   "content": "Mọi thứ trong tranh như đang chờ cơn bão. Màu sắc dịu, ánh sáng mềm, xanh lá và xanh lam chiếm ưu thế. Phong cảnh không chỉ là phông nền mà là một đóng góp đáng kể cho tranh phong cảnh thời kỳ đầu. Bức tranh có một bầu không khí 'im lặng' vẫn cuốn hút người xem hôm nay."},
  {"code": "C9", "topic": "Giấu dưới gầm giường năm 1943", "source": W, "keywords": ["chiến tranh", "1943", "giấu", "rotondi", "quân đức"],
   "trigger_condition": "Hỏi bức tranh có câu chuyện gì trong chiến tranh",
   "content": "Tháng 9 năm 1943, giáo sư Pasquale Rotondi, thanh tra của cơ quan quản lý nghệ thuật Ý, đã đặt bức tranh dưới gầm giường của mình để giấu khỏi quân Đức."},
  {"code": "C10", "topic": "Bức tranh trong văn hóa", "source": W, "keywords": ["byron", "jan morris", "tiểu thuyết", "nổi tiếng", "yêu thích"],
   "trigger_condition": "Hỏi bức tranh nổi tiếng thế nào, ai yêu thích",
   "content": "Đây là bức tranh yêu thích của nhà thơ Lord Byron, vì sự mơ hồ của nó cho phép người xem tự nghĩ ra câu chuyện của mình. Nhà văn Jan Morris gọi nó là một bức tranh 'bị ám', mang một 'câu đố treo lơ lửng mãi mãi'. Bức tranh xuất hiện trong nhiều tiểu thuyết, thơ và cả một bản nhạc."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Bức tranh vẽ cảnh gì?",
                     "Người đàn ông cầm gậy là ai?", "Con chim trên mái nhà là gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: người đàn ông cầm gậy bên trái, người mẹ cho con bú bên phải, thành phố trắng và tia chớp ở giữa. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Yên lặng", "Bạn cảm được sự yên lặng: không ai nói, không ai chạy, dù trời sắp bão.", q("Q1.1_A")),
   ("Hồi hộp, chờ đợi", "Bạn thấy sự hồi hộp: tia chớp đã lóe, cơn mưa như sắp đổ xuống.", q("Q1.1_B")),
   ("Bí ẩn", "Bạn thấy bí ẩn: hai người là ai, vì sao họ ở đây?", q("Q1.1_C")),
   ("Mơ màng", "Bạn thấy mơ màng: màu xanh dịu, ánh sáng mềm, như một giấc mơ.", q("Q1.1_D")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng của người mẹ đang cho con bú.", q("Q1.1_E")),
   ("Cô đơn", "Bạn thấy hai con người đứng xa nhau, mỗi người một góc.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự yên lặng trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Dòng sông", "Bạn thấy sự yên lặng ở dòng sông phẳng như gương dưới cây cầu.", b("BRANCH_2D")),
   ("Người mẹ ngồi yên", "Bạn thấy người mẹ ngồi yên, đứa trẻ bú, không ai vội vàng.", b("BRANCH_2B")),
   ("Dáng đứng thư thái", "Bạn thấy người đàn ông đứng thư thái, như không lo gì về cơn bão.", b("BRANCH_2A")),
   ("Màu xanh dịu", "Bạn thấy sự yên lặng trong màu xanh dịu và ánh sáng mềm.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự yên lặng ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự hồi hộp thường đến từ điều sắp xảy ra. Bạn thấy nó rõ nhất ở đâu?", [
   ("Tia chớp", "Bạn thấy sự hồi hộp ở tia chớp vàng giữa trời.", b("BRANCH_2C")),
   ("Mây xanh xám", "Bạn thấy những đám mây xanh xám nặng nề kéo đến.", b("BRANCH_2C")),
   ("Ánh mắt nhìn thẳng", "Bạn thấy người phụ nữ ngẩng lên nhìn, như vừa nghe tiếng động.", b("BRANCH_2B")),
   ("Ánh sáng lạ trên cảnh vật", "Bạn thấy ánh sáng lạ phủ lên nhà cửa, như lúc trời sắp bão.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi sự hồi hộp ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bí ẩn thường nằm ở những câu hỏi chưa có lời đáp. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người đàn ông cầm gậy", "Bạn thắc mắc người đàn ông cầm gậy là ai, đang làm gì.", b("BRANCH_2A")),
   ("Người mẹ ngoài trời", "Bạn thắc mắc vì sao người mẹ ngồi ngoài trời giữa lúc sắp bão.", b("BRANCH_2B")),
   ("Hai cột đá gãy", "Bạn thắc mắc về hai cột đá gãy đứng giữa cỏ.", b("BRANCH_2E")),
   ("Con cò trên mái nhà", "Bạn để ý con chim trắng nhỏ trên mái nhà, như một dấu hiệu.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo những câu hỏi ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cảm giác mơ màng thường đến từ màu sắc và ánh sáng. Bạn thấy nó ở đâu?", [
   ("Màu xanh dịu", "Bạn thấy màu xanh lá, xanh lam dịu phủ khắp tranh.", b("BRANCH_2E"), CL),
   ("Những ngôi nhà trắng", "Bạn thấy thành phố trắng xa xa như trong mơ.", b("BRANCH_2D")),
   ("Mây xanh xám", "Bạn thấy bầu trời mờ mịt mây.", b("BRANCH_2C")),
   ("Tấm khăn trắng", "Bạn để ý tấm khăn trắng mềm trên vai người mẹ.", b("BRANCH_2B")),
 ], fb="Mình cùng xem giấc mơ ấy được vẽ ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự dịu dàng trong tranh hiện ra ở đâu rõ nhất với bạn?", [
   ("Đứa trẻ đang bú", "Bạn thấy sự dịu dàng ở đứa trẻ nép vào mẹ.", b("BRANCH_2B")),
   ("Gương mặt mỉm cười", "Bạn thấy người đàn ông mỉm cười hiền.", b("BRANCH_2A")),
   ("Con cò trên mái nhà", "Bạn để ý con cò trên mái, như đang canh giữ.", b("BRANCH_2D")),
   ("Ánh sáng mềm", "Bạn thấy ánh sáng mềm làm mọi thứ dịu lại.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự dịu dàng ấy nằm ở đâu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Hai con người đứng xa nhau. Bạn thấy sự cô đơn rõ nhất ở đâu?", [
   ("Người đàn ông cầm gậy", "Bạn thấy người đàn ông đứng một mình bên trái.", b("BRANCH_2A")),
   ("Người mẹ ngoài trời", "Bạn thấy người mẹ ngồi một mình với con trong bụi cây.", b("BRANCH_2B")),
   ("Khoảng trống ở giữa", "Bạn thấy khoảng trống giữa hai người như một dòng sông ngăn cách.", b("BRANCH_2E")),
   ("Thành phố vắng người", "Bạn thấy thành phố xa không một bóng người.", b("BRANCH_2D")),
 ], fb="Khoảng cách giữa các nhân vật cũng là một phần câu chuyện.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người đàn ông", "Bạn chọn người đàn ông cầm gậy, mình cùng nhìn anh nhé.", b("BRANCH_2A")),
   ("Người mẹ và đứa trẻ", "Bạn chọn người mẹ bên phải, mình cùng nhìn cô và đứa trẻ nhé.", b("BRANCH_2B")),
   ("Tia chớp", "Bạn chọn bầu trời, mình cùng nhìn tia chớp nhé.", b("BRANCH_2C")),
   ("Thành phố và cây cầu", "Bạn chọn phía xa, mình cùng nhìn thành phố, cây cầu và con cò nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cách bức tranh chia không gian và những sắc xanh nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người đàn ông bên trái nhé. Điều gì ở anh thu hút bạn đầu tiên?", [
   ("Gương mặt mỉm cười", "Bạn để ý gương mặt: anh mỉm cười, liếc mắt sang bên.", q("Q2A.2_A")),
   ("Cây gậy dài", "Bạn để ý cây gậy dài anh chống xuống đất.", q("Q2A.2_B")),
   ("Dáng đứng thư thái", "Bạn để ý dáng đứng: một chân chịu lực, một tay chống hông.", q("Q2A.2_C")),
   ("Áo đỏ", "Bạn để ý chiếc áo khoác đỏ và quần sọc của anh.", q("Q2A.2_C")),
 ], fb="Người đàn ông là nhân vật gần người xem nhất, nhưng cũng khó đoán nhất."),
 "Q2A.2_A": Q("Mình đã phóng to gương mặt người đàn ông trên màn hình rồi đó: anh mỉm cười, mắt liếc sang trái, không nhìn người phụ nữ. Ánh nhìn ấy cho bạn cảm giác gì?", [
   ("Thản nhiên", "Bạn thấy anh thản nhiên, như không có gì đáng lo.", None),
   ("Đang canh chừng", "Bạn thấy anh như đang canh chừng điều gì đó.", None),
   ("Lơ đãng", "Bạn thấy anh lơ đãng, nghĩ chuyện riêng.", None),
   ("Mình không chắc", "Không chắc cũng dễ hiểu, gương mặt khá nhỏ và tối.", None),
 ], fb="Người đàn ông nhìn đi nơi khác, như không thuộc về cùng một câu chuyện.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Người đàn ông không nhìn người phụ nữ, người phụ nữ cũng không nhìn anh. Bạn nghĩ họ có quen nhau không?", [
   ("Có, họ là một gia đình", "Bạn nghĩ họ là vợ chồng, chỉ đang nghỉ chân.", None),
   ("Không, họ là người lạ", "Bạn nghĩ họ chỉ tình cờ ở cùng một chỗ.", None),
   ("Không thể biết", "Bạn thấy bức tranh cố ý không cho mình biết.", None),
 ], fb="Không ai biết chắc mối liên hệ giữa hai người.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi hai người có quan hệ gì", "C2")),
 "Q2A.4_A": Q("Nếu phải đặt cho người đàn ông một vai, bạn chọn vai nào?", [
   ("Người lính", "Bạn chọn người lính, với cây gậy như ngọn giáo.", None),
   ("Người chăn cừu", "Bạn chọn người chăn cừu, với cây gậy dài.", None),
   ("Người bảo vệ", "Bạn chọn người bảo vệ mẹ con người phụ nữ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, chính các nhà nghiên cứu cũng mỗi người một ý.", None),
 ], fb="Các nhà nghiên cứu từng gọi anh là người lính, người chăn cừu, người du mục.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi người đàn ông là ai", "C5")),
 "Q2A.2_B": Q("Bạn thử nhìn cây gậy dài: nó cao hơn cả người đàn ông, chống thẳng xuống đất. Bạn nghĩ đó là gì?", [
   ("Một ngọn giáo", "Bạn nghĩ đó là ngọn giáo của người lính.", None),
   ("Gậy chăn cừu", "Bạn nghĩ đó là gậy của người chăn cừu.", None),
   ("Gậy đi đường", "Bạn nghĩ đó là gậy của một người lữ hành.", None),
 ], fb="Một đồ vật đơn giản có thể mở ra nhiều cách hiểu.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ảnh X-quang cho thấy ở chỗ người đàn ông, ban đầu Giorgione vẽ một người phụ nữ khỏa thân khác. Biết vậy, bạn thấy thế nào?", [
   ("Bất ngờ", "Bạn bất ngờ: cả câu chuyện có thể đã khác hẳn.", None),
   ("Họa sĩ đổi ý giữa chừng", "Bạn nghĩ Giorgione đổi ý khi đang vẽ, như đang tìm câu chuyện.", None),
   ("Càng bí ẩn hơn", "Bạn thấy điều đó làm bức tranh càng khó giải.", None),
 ], fb="Có người cho rằng điều này cho thấy Giorgione không vẽ theo một câu chuyện có sẵn.", d=q("Q2A.4_B"),
    **trig("Người dùng hỏi X-quang cho thấy gì", "C6")),
 "Q2A.4_B": Q("Nếu chỗ ấy vẫn là một người phụ nữ, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Bớt căng thẳng", "Bạn thấy hai người phụ nữ sẽ làm cảnh nhẹ nhàng hơn.", None),
   ("Mất sự đối lập", "Bạn thấy sẽ mất sự đối lập đứng và ngồi, mặc áo và không mặc.", None),
   ("Vẫn bí ẩn", "Bạn thấy bức tranh vẫn bí ẩn như thế.", None),
 ], fb="Tưởng tượng một nhân vật khác giúp thấy vai trò của nhân vật hiện tại.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Người đàn ông đứng dồn sức lên một chân, tay chống hông, áo đỏ nổi trên nền cây xanh. Dáng đứng ấy cho bạn cảm giác gì?", [
   ("Tự tin", "Bạn thấy anh tự tin, thong thả.", None),
   ("Như tượng cổ", "Bạn thấy anh đứng như một bức tượng Hy Lạp.", None),
   ("Đang nghỉ", "Bạn thấy anh đang nghỉ chân sau một chặng đường.", None),
 ], fb="Dáng đứng dồn sức lên một chân gọi là contrapposto.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Màu áo đỏ của người đàn ông là một trong số ít màu ấm giữa bức tranh xanh. Bạn thấy nó làm gì?", [
   ("Kéo mắt về bên trái", "Bạn thấy màu đỏ kéo mắt về phía anh.", None),
   ("Cân với khăn trắng", "Bạn thấy áo đỏ bên trái cân với khăn trắng bên phải.", None),
   ("Làm tranh ấm lên", "Bạn thấy áo đỏ làm bức tranh bớt lạnh.", None),
 ], fb="Một mảng màu ấm giữa nền xanh có sức hút rất lớn.", d=b("BRANCH_3A")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người phụ nữ bên phải nhé. Điều gì ở cô thu hút bạn đầu tiên?", [
   ("Ánh mắt nhìn thẳng", "Bạn để ý ánh mắt cô nhìn thẳng ra phía người xem.", q("Q2B.2_A")),
   ("Đứa trẻ đang bú", "Bạn để ý đứa trẻ nép vào mẹ, đang bú.", q("Q2B.2_B")),
   ("Tấm khăn trắng", "Bạn để ý tấm khăn trắng khoác trên vai cô.", q("Q2B.2_C")),
   ("Chỗ ngồi giữa bụi cây", "Bạn để ý cô ngồi giữa bụi cây, trên một tấm vải trắng.", q("Q2B.2_C")),
 ], fb="Người phụ nữ là nhân vật duy nhất nhìn ra phía người xem."),
 "Q2B.2_A": Q("Mình đã phóng to người phụ nữ trên màn hình rồi đó: cô khoác khăn trắng, cho con bú, ngẩng lên nhìn thẳng ra. Ánh mắt ấy cho bạn cảm giác gì?", [
   ("Như bị bắt gặp", "Bạn thấy mình như vừa bắt gặp một khoảnh khắc riêng tư.", None),
   ("Cảnh giác", "Bạn thấy cô cảnh giác, như muốn hỏi bạn là ai.", None),
   ("Bình thản", "Bạn thấy cô bình thản, không sợ hãi.", None),
   ("Buồn", "Bạn thấy trong mắt cô một nỗi buồn khó gọi tên.", None),
 ], fb="Ánh mắt nhìn ra kéo người xem vào bên trong bức tranh.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Cô nhìn bạn, còn người đàn ông nhìn đi nơi khác. Bạn thấy mình đứng ở đâu trong câu chuyện?", [
   ("Như một người lạ đi ngang", "Bạn thấy mình là người lạ vừa đi ngang qua.", None),
   ("Như người được chờ đợi", "Bạn thấy cô như đang chờ chính bạn.", None),
   ("Như người đứng ngoài", "Bạn thấy mình chỉ đứng ngoài nhìn vào.", None),
 ], fb="Ánh mắt nhân vật đặt người xem vào một vị trí trong câu chuyện.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Từ rất lâu, người ta đã gọi cô là một người phụ nữ du mục. Bạn thấy cách gọi ấy hợp không?", [
   ("Hợp", "Bạn thấy hợp: cô ngồi ngoài trời, như không có nhà.", None),
   ("Không hẳn", "Bạn thấy cô có thể là bất cứ ai.", None),
   ("Mình muốn biết thêm", "Bạn muốn biết thêm các cách hiểu khác, mình sẽ kể ở phần sau nhé.", None),
 ], fb="Ở Ý, bức tranh còn được gọi là 'Người phụ nữ du mục và người lính'.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi người phụ nữ là ai", "C4")),
 "Q2B.2_B": Q("Bạn thử nhìn đứa trẻ: em nép bên mẹ, bú sữa, không biết gì về cơn bão. Chi tiết ấy cho bạn cảm giác gì?", [
   ("Bình yên", "Bạn thấy một góc bình yên giữa trời sắp bão.", None),
   ("Mong manh", "Bạn thấy đứa trẻ mong manh trước thiên nhiên.", None),
   ("Ấm áp", "Bạn thấy hơi ấm của tình mẹ con.", None),
 ], fb="Một đứa trẻ vô tư làm cơn bão phía xa càng rõ hơn.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Thường thì đứa trẻ nằm trong lòng mẹ, nhưng ở đây em nằm bên cạnh. Bạn thấy tư thế ấy thế nào?", [
   ("Tự nhiên", "Bạn thấy đó là cách cho con bú rất tự nhiên.", None),
   ("Lạ", "Bạn thấy tư thế ấy hơi lạ.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lại vị trí đứa trẻ nhé.", None),
 ], fb="Tư thế khác thường của người mẹ là một điều các nhà nghiên cứu đã để ý.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về tư thế người mẹ", "C4")),
 "Q2B.2_C": Q("Người phụ nữ ngồi trên một tấm vải trắng giữa bụi cây, chỉ khoác một tấm khăn trên vai. Bạn nghĩ vì sao cô ở ngoài trời?", [
   ("Cô không có nhà", "Bạn nghĩ cô là người lang thang, không có nhà.", None),
   ("Cô đang nghỉ chân", "Bạn nghĩ cô đang nghỉ chân trên đường đi xa.", None),
   ("Cô vừa bị đuổi đi", "Bạn nghĩ cô vừa phải rời khỏi một nơi nào đó.", None),
 ], fb="Có người nhìn cảnh này như Eva sau khi rời vườn Địa Đàng.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi có phải Adam và Eva không", "C3")),
 "Q2B.3_C": Q("Những bụi cây quanh người phụ nữ như che cô lại. Bạn thấy chúng làm gì cho bức tranh?", [
   ("Tạo một góc kín", "Bạn thấy bụi cây tạo một góc riêng cho hai mẹ con.", None),
   ("Tách cô khỏi người đàn ông", "Bạn thấy bụi cây và dòng nước tách cô khỏi người đàn ông.", None),
   ("Làm cô hòa vào thiên nhiên", "Bạn thấy cô như một phần của thiên nhiên.", None),
 ], fb="Thiên nhiên trong tranh này cũng là một nhân vật.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn lên bầu trời, nơi có tia chớp nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tia chớp", "Bạn để ý tia chớp vàng mảnh giữa trời.", q("Q2C.2_A")),
   ("Mây xanh xám", "Bạn để ý những đám mây xanh xám dày đặc.", q("Q2C.2_B")),
   ("Ánh sáng lạ trên cảnh vật", "Bạn để ý ánh sáng lạ phủ lên nhà cửa và cây cối.", q("Q2C.2_C")),
 ], fb="Tia chớp là thứ duy nhất 'chuyển động' trong một bức tranh lặng."),
 "Q2C.2_A": Q("Mình đã phóng to tia chớp trên màn hình rồi đó: một vệt vàng mảnh xé xuống giữa những đám mây. Tia chớp ấy cho bạn cảm giác gì?", [
   ("Căng thẳng", "Bạn thấy căng thẳng, như sắp có chuyện.", None),
   ("Đẹp lạ", "Bạn thấy tia chớp đẹp lạ, như một nét vẽ vàng.", None),
   ("Nhỏ, không đáng sợ", "Bạn thấy tia chớp nhỏ, không đáng sợ lắm.", None),
   ("Mình không nhìn rõ", "Không sao, tia chớp khá mảnh; bạn thử nhìn khoảng trời trên thành phố nhé.", None),
 ], fb="Một tia chớp nhỏ đủ đặt tên cho cả bức tranh.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Tia chớp lóe lên, nhưng không ai trong tranh giật mình. Bạn thấy điều đó lạ không?", [
   ("Lạ", "Bạn thấy lạ: ai cũng bình thản trước cơn bão.", None),
   ("Không lạ, họ chưa thấy", "Bạn nghĩ họ chưa thấy, tia chớp ở rất xa.", None),
   ("Như thời gian ngừng lại", "Bạn thấy như khoảnh khắc bị dừng lại ngay lúc ấy.", None),
 ], fb="Sự bình thản trước tia chớp là một phần bí ẩn của bức tranh.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Có nhà nghiên cứu cho rằng tia chớp tượng trưng cho Thiên Chúa vừa đuổi Adam và Eva khỏi vườn Địa Đàng. Bạn thấy cách hiểu ấy thế nào?", [
   ("Thuyết phục", "Bạn thấy hợp với người mẹ ngoài trời và thành phố xa.", None),
   ("Có thể, nhưng chưa chắc", "Bạn thấy có lý nhưng vẫn chỉ là một giả thuyết.", None),
   ("Mình thích nghĩ nó chỉ là cơn bão", "Bạn thích nhìn tia chớp như một cơn bão thật, và cách nhìn ấy cũng hợp lý.", None),
 ], fb="Tia chớp có thể là thiên nhiên, cũng có thể là biểu tượng.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi tia chớp có ý nghĩa gì", "C3")),
 "Q2C.2_B": Q("Bạn thử nhìn những đám mây: xanh xám, dày, kéo đến từ phía sau thành phố. Chúng cho bạn cảm giác gì?", [
   ("Nặng nề", "Bạn thấy mây nặng nề, sắp mưa.", None),
   ("Mềm mại", "Bạn thấy mây mềm như bông.", None),
   ("Đe dọa", "Bạn thấy mây như đang đe dọa thành phố.", None),
 ], fb="Bầu trời là nơi cơn bão được báo trước.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nếu bầu trời trong xanh, không mây không chớp, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Thành một cảnh đồng quê yên bình", "Bạn thấy bức tranh sẽ thành một buổi dã ngoại yên bình.", None),
   ("Mất sự hồi hộp", "Bạn thấy mất cảm giác chờ đợi.", None),
   ("Mất cái tên", "Bạn thấy bức tranh sẽ không còn là 'Cơn bão'.", None),
 ], fb="Thử bỏ một chi tiết là cách thấy chi tiết ấy làm gì.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Ánh sáng trước cơn bão phủ lên những ngôi nhà trắng một màu lạ. Bạn thấy ánh sáng ấy thế nào?", [
   ("Như phát sáng", "Bạn thấy những ngôi nhà như phát sáng trên nền trời tối.", None),
   ("Lạnh", "Bạn thấy ánh sáng xanh lạnh.", None),
   ("Như trong mơ", "Bạn thấy ánh sáng làm cảnh như trong mơ.", None),
 ], fb="Ánh sáng trước bão là một khoảnh khắc rất ngắn mà họa sĩ giữ lại.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về ánh sáng, màu sắc", "C8")),
 "Q2C.3_C": Q("Bạn đã bao giờ thấy ánh sáng như vậy ngoài đời, ngay trước một cơn mưa lớn chưa?", [
   ("Có, rất giống", "Bạn nhận ra khoảnh khắc ấy: trời tối mà nhà cửa lại sáng lạ.", None),
   ("Chưa để ý", "Bạn chưa để ý, lần tới trời sắp mưa bạn có thể thử nhìn.", None),
   ("Mình thấy khác", "Bạn thấy ngoài đời khác, bức tranh mơ màng hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn ra phía xa: thành phố, cây cầu và dòng sông nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Con cò trên mái nhà", "Bạn để ý con chim trắng nhỏ trên mái nhà bên phải.", q("Q2D.2_A")),
   ("Cây cầu gỗ", "Bạn để ý cây cầu gỗ bắc ngang dòng sông.", q("Q2D.2_B")),
   ("Những ngôi nhà trắng", "Bạn để ý những ngôi nhà, tháp vuông màu trắng.", q("Q2D.2_B")),
   ("Dòng sông", "Bạn để ý dòng sông xanh chảy giữa hai người.", q("Q2D.2_C")),
 ], fb="Phía xa là một thành phố lặng im, không một bóng người."),
 "Q2D.2_A": Q("Mình đã phóng to mái nhà bên phải trên màn hình rồi đó: một con cò trắng nhỏ đứng trên mái. Bạn nghĩ nó thêm gì cho bức tranh?", [
   ("Một dấu hiệu", "Bạn nghĩ con cò là một dấu hiệu, một biểu tượng.", None),
   ("Sự sống bình thường", "Bạn thấy con cò cho biết đây là một nơi có người ở.", None),
   ("Không gì đặc biệt", "Bạn thấy nó chỉ là một con chim.", None),
   ("Mình không nhìn thấy nó", "Không sao, con cò rất nhỏ; bạn thử nhìn mái ngôi nhà trắng bên phải nhé.", None),
 ], fb="Cò đôi khi tượng trưng cho tình thương cha mẹ dành cho con.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi con chim trên mái nhà là gì", "C7")),
 "Q2D.3_A": Q("Con cò, biểu tượng của tình thương cha mẹ, đứng ngay trên đầu người mẹ đang cho con bú. Bạn thấy sự trùng hợp ấy thế nào?", [
   ("Như có chủ ý", "Bạn thấy họa sĩ cố ý đặt con cò ở đó.", None),
   ("Một lời nhắn nhỏ", "Bạn thấy con cò như lời nhắn về tình mẹ.", None),
   ("Có thể chỉ là tình cờ", "Bạn nghĩ có thể chỉ là tình cờ, và cách nghĩ ấy cũng có lý.", None),
 ], fb="Những biểu tượng nhỏ là cách tranh xưa 'nói thầm' với người xem.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử nhìn thành phố: những ngôi nhà trắng, tháp vuông, một cây cầu gỗ, nhưng không có ai. Thành phố cho bạn cảm giác gì?", [
   ("Vắng lặng", "Bạn thấy một thành phố vắng lặng.", None),
   ("Như trong mơ", "Bạn thấy thành phố như hiện ra trong mơ.", None),
   ("Như một nơi xa không tới được", "Bạn thấy thành phố như một nơi xa không bao giờ tới được.", None),
 ], fb="Có người cho rằng thành phố xa ấy là Thiên Đường đã mất.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi thành phố là nơi nào", "C3")),
 "Q2D.3_B": Q("Cây cầu gỗ nối hai bờ sông, nhưng không ai đi qua. Bạn nghĩ cây cầu thêm gì cho bức tranh?", [
   ("Một lối đi", "Bạn thấy cây cầu là lối về thành phố.", None),
   ("Đường ngang giữ thăng bằng", "Bạn thấy cây cầu như một đường ngang giữ thăng bằng cho tranh.", None),
   ("Sự trống vắng", "Bạn thấy cây cầu vắng càng làm cảnh trống trải.", None),
 ], fb="Cây cầu là đường ngang dẫn mắt từ trái sang phải.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Dòng sông chảy ngay giữa người đàn ông và người phụ nữ. Bạn thấy nó làm gì?", [
   ("Ngăn cách hai người", "Bạn thấy dòng sông như ranh giới giữa hai người.", None),
   ("Dẫn mắt ra xa", "Bạn thấy dòng sông dẫn mắt vào sâu tới thành phố.", None),
   ("Làm cảnh mát dịu", "Bạn thấy nước làm bức tranh mát và dịu.", None),
 ], fb="Nước ở giữa tranh vừa nối vừa tách.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nếu không có dòng sông, hai người ngồi sát nhau trên cùng một bãi cỏ, bạn nghĩ bức tranh sẽ khác đi ra sao?", [
   ("Như một gia đình", "Bạn thấy họ sẽ giống một gia đình hơn.", None),
   ("Bớt bí ẩn", "Bạn thấy bức tranh sẽ bớt bí ẩn.", None),
   ("Không khác mấy", "Bạn thấy hai người vẫn không nhìn nhau, vẫn xa cách.", None),
 ], fb="Khoảng cách trong tranh là một phần của câu chuyện.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy hai nhân vật được đặt ở đâu?", [
   ("Ở hai góc dưới", "Bạn thấy hai người bị đẩy ra hai góc dưới, xa nhau.", None),
   ("Như hai khung cửa", "Bạn thấy hai người như hai cánh cửa mở vào phong cảnh.", None),
   ("Nhỏ so với phong cảnh", "Bạn thấy hai người nhỏ so với cây cối và bầu trời.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn khoảng trống giữa hai người nhé.", None),
 ], fb="Đặt người ở rìa, phong cảnh ở giữa là một lựa chọn rất mới thời ấy.", d=q("Q2E.2")),
 "Q2E.2": Q("Chính giữa bức tranh không có người, chỉ có dòng sông, cây cầu, thành phố và tia chớp. Bạn thấy điều đó nói gì?", [
   ("Phong cảnh là nhân vật chính", "Bạn thấy phong cảnh mới là nhân vật chính.", None),
   ("Một khoảng trống để suy nghĩ", "Bạn thấy khoảng giữa để người xem tự điền câu chuyện.", None),
   ("Hơi lạ", "Bạn thấy lạ vì quen thấy người ở giữa tranh.", None),
 ], fb="Bức tranh là một bước quan trọng của tranh phong cảnh thời kỳ đầu.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về phong cảnh", "C8")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che hai người đi, chỉ nhìn phong cảnh. Khi không có người, bạn thấy phong cảnh giống gì?", [
   ("Vẫn đầy cảm xúc", "Bạn thấy phong cảnh vẫn đầy cảm xúc, tự nó kể chuyện.", None),
   ("Trống vắng", "Bạn thấy phong cảnh trống vắng, thiếu điểm dừng.", None),
   ("Như một bức tranh phong cảnh thật sự", "Bạn thấy nó đứng được một mình như một bức tranh phong cảnh.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Tách phong cảnh ra giúp thấy nó quan trọng thế nào.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Những ngôi nhà trắng", "Bạn thấy những ngôi nhà trắng sáng lên dưới trời bão.", q("Q2E.3_A")),
   ("Tấm khăn trắng", "Bạn thấy tấm khăn trắng của người mẹ sáng nhất tiền cảnh.", q("Q2E.3_A")),
   ("Tia chớp", "Bạn thấy tia chớp là vệt sáng mạnh nhất, dù nhỏ.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng xanh lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng trong tranh này mềm và lạ như trước một cơn bão.", _light_entry=True),
 "Q2E.3_A": Q("Những mảng trắng, ngôi nhà và tấm khăn, sáng lên giữa màu xanh tối. Bạn thấy chúng tạo cảm giác gì?", [
   ("Như những ngọn đèn", "Bạn thấy chúng như những đốm sáng dẫn mắt.", None),
   ("Lạnh và lạ", "Bạn thấy chúng sáng một cách lạnh và lạ.", None),
   ("Nối trước và sau", "Bạn thấy màu trắng nối người mẹ với thành phố phía xa.", None),
 ], fb="Màu trắng lặp lại là sợi chỉ nối các vùng xa nhau.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Xanh lá cây, xanh lam của trời và sông chiếm gần hết bức tranh. Bạn thấy những màu ấy làm gì?", [
   ("Làm tranh dịu", "Bạn thấy màu xanh làm bức tranh dịu và lặng.", None),
   ("Tạo không khí ẩm ướt", "Bạn thấy màu xanh như hơi ẩm trước mưa.", None),
   ("Hơi u buồn", "Bạn thấy màu xanh tối làm tranh hơi u buồn.", None),
 ], fb="Màu dịu, ánh sáng mềm, xanh lá và xanh lam chiếm ưu thế.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu sắc", "C8")),
 "Q2E.3_C": Q("Tia chớp sáng nhất mà lại nhỏ nhất. Bạn thấy sự đối lập ấy thế nào?", [
   ("Như một tiếng động nhỏ", "Bạn thấy tia chớp như một tiếng động nhỏ trong sự im lặng.", None),
   ("Rất tinh tế", "Bạn thấy họa sĩ không cần chớp lớn vẫn đủ gợi bão.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lại khoảng trời trên thành phố nhé.", None),
 ], fb="Một điểm sáng nhỏ có thể giữ nhịp cho cả bức tranh.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to hai cột đá gãy trên màn hình rồi đó: hai khúc cột trắng đứng trên một bệ gạch giữa cỏ. Bạn nghĩ chúng thêm gì cho bức tranh?", [
   ("Dấu vết thời gian", "Bạn thấy chúng là tàn tích của một thời đã qua.", None),
   ("Một biểu tượng", "Bạn nghĩ cột gãy có thể tượng trưng cho điều gì đó bị mất.", None),
   ("Một điểm sáng ở giữa", "Bạn thấy hai cột trắng là điểm sáng giữa nền xanh.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn ngay sau lưng người đàn ông nhé.", None),
 ], fb="Không ai biết chắc ý nghĩa của hai cột gãy, như nhiều điều khác trong tranh.", d=b("BRANCH_3C")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Người đàn ông nhìn sang trái, người phụ nữ nhìn ra người xem. Bạn thấy hai ánh mắt ấy nói gì?",
   "Nếu hai người quay sang nhìn nhau, bạn nghĩ bức tranh sẽ bớt hay thêm bí ẩn?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Đứa trẻ bú yên lành dưới một bầu trời có chớp. Bạn thấy hai điều ấy đặt cạnh nhau thế nào?",
   "Nếu người mẹ ôm con chạy tránh bão, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Tia chớp lóe ngay trên thành phố trắng vắng người. Bạn thấy thành phố ấy đang chờ điều gì?",
   "Nếu thành phố đông người, ai cũng chạy tránh mưa, bạn nghĩ không khí còn im lặng không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Con cò trên mái nhà và người mẹ cho con bú cùng nói về tình thương. Bạn thấy chúng nối với nhau thế nào?",
   "Nếu chỉ giữ một trong hai chi tiết ấy, bạn chọn giữ chi tiết nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Người đàn ông đứng ở rìa trái, phong cảnh chiếm giữa tranh. Bạn thấy ai mới là nhân vật chính?",
   "Nếu người đàn ông đứng giữa tranh, bạn nghĩ phong cảnh có còn quan trọng như vậy không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Màu xanh dịu và tia chớp vàng nhỏ cùng tạo không khí trước bão. Bạn thấy chúng hợp nhau thế nào?",
   "Nếu tia chớp to và sáng hơn nhiều, bạn nghĩ bức tranh còn 'im lặng' không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Yên lặng", "Bạn thấy sự yên lặng: không ai nói, không ai chạy.", q("Q3A.2_A")),
   ("Hồi hộp, chờ đợi", "Bạn thấy sự chờ đợi trước một cơn bão sắp đến.", q("Q3A.2_B")),
   ("Bí ẩn", "Bạn thấy bí ẩn: ai, ở đâu, vì sao, đều chưa có lời đáp.", q("Q3A.2_C")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng của người mẹ và phong cảnh xanh.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: bình yên ở tiền cảnh, căng thẳng trên trời.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự yên lặng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở dòng sông phẳng", "Bạn thấy sự yên lặng ở mặt sông phẳng.", None),
   ("Ở hai con người", "Bạn thấy sự yên lặng ở hai người không nói với nhau.", None),
   ("Ở thành phố vắng", "Bạn thấy sự yên lặng ở thành phố không bóng người.", None),
 ], fb="Bức tranh có một bầu không khí 'im lặng' vẫn cuốn hút người xem hôm nay.", d=q("Q3A.4"),
    **trig("Người dùng hỏi về không khí bức tranh", "C8")),
 "Q3A.2_B": Q("Sự chờ đợi ấy làm bạn cảm thấy thế nào?", [
   ("Hồi hộp", "Bạn thấy hồi hộp, như chính mình đang chờ mưa.", None),
   ("Lo lắng cho mẹ con", "Bạn lo cho mẹ con người phụ nữ ngoài trời.", None),
   ("Thích thú", "Bạn thích cảm giác khoảnh khắc ngay trước khi điều gì xảy ra.", None),
 ], fb="Khoảnh khắc ngay trước một biến cố thường giữ người xem lâu nhất.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự chờ đợi rõ hơn. Đó là chi tiết nào?", [
   ("Tia chớp", "Bạn chọn tia chớp giữa trời.", q("Q3A.4")),
   ("Mây xanh xám", "Bạn chọn những đám mây nặng.", q("Q3A.4")),
   ("Người phụ nữ nhìn ra", "Bạn chọn ánh mắt người mẹ nhìn ra; mình cùng nghĩ thêm về ai nhìn ai nhé.", q("Q3B.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Điều bí ẩn nhất với bạn là gì?", [
   ("Hai người là ai", "Bạn thấy bí ẩn nhất là danh tính hai người.", None),
   ("Bức tranh kể chuyện gì", "Bạn thấy bí ẩn nhất là câu chuyện phía sau.", None),
   ("Những chi tiết lạ", "Bạn thấy bí ẩn ở cột gãy, con cò, tia chớp.", None),
 ], fb="Không có tài liệu nào thời ấy giải thích bức tranh.", d=q("Q3A.4"),
    **trig("Người dùng hỏi bức tranh vẽ cảnh gì", "C2")),
 "Q3A.2_D": Q("Sự dịu dàng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở người mẹ", "Bạn thấy nó ở người mẹ cho con bú.", None),
   ("Ở màu xanh", "Bạn thấy nó ở màu xanh dịu khắp tranh.", None),
   ("Ở ánh sáng mềm", "Bạn thấy nó ở ánh sáng mềm phủ lên cảnh vật.", None),
 ], fb="Sự dịu dàng làm cơn bão phía xa bớt đáng sợ.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ tiền cảnh lên bầu trời, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ bình yên sang căng thẳng", "Bạn thấy từ mẹ con bình yên lên tia chớp căng thẳng.", None),
   ("Từ gần gũi sang xa lạ", "Bạn thấy từ con người gần gũi sang thành phố xa lạ.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ người mẹ lên tia chớp một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc theo chiều sâu là đọc bức tranh như một hành trình.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người phụ nữ", "Bạn muốn nhìn lại người phụ nữ, mình cùng quay lại bên phải nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Ai nhìn ai", "Bạn chọn nghĩ về ánh mắt của hai người và của chính mình.", b("BRANCH_3B")),
   ("Một câu đố không lời giải", "Bạn chọn thử các cách hiểu khác nhau về bức tranh.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể kể một câu chuyện, cũng có thể chỉ giữ lại một tâm trạng. Theo bạn, bức tranh này giữ lại điều gì?", [
   ("Một câu chuyện", "Bạn tin bức tranh kể một câu chuyện có thật, chỉ là mình chưa biết.", None),
   ("Một tâm trạng", "Bạn thấy bức tranh giữ lại tâm trạng trước cơn bão.", None),
   ("Một phong cảnh", "Bạn thấy bức tranh trước hết là một phong cảnh.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Có người cho rằng Giorgione không định vẽ một chủ đề cụ thể nào.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy cùng sự im lặng ấy.", None),
   ("Có lẽ khác", "Bạn nghĩ mỗi người sẽ tự kể một câu chuyện khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người thích tia chớp, người thích người mẹ, người thích thành phố.", None),
 ], fb="Nhà thơ Byron yêu bức tranh này chính vì ai cũng tự kể được câu chuyện của mình.", d=q("Q3A.7"),
    **trig("Người dùng hỏi ai yêu thích bức tranh", "C10")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Người phụ nữ nhìn thẳng ra bạn, người đàn ông nhìn đi nơi khác. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người vừa tới", "Bạn thấy mình như người vừa bước tới, làm người mẹ ngẩng lên.", q("Q3B.2_A")),
   ("Như người đứng xem lén", "Bạn thấy mình như đang xem lén một khoảnh khắc riêng.", q("Q3B.2_B")),
   ("Như người đứng cạnh người đàn ông", "Bạn thấy mình đứng cùng phía với người đàn ông.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người vừa tới, bạn muốn nói gì với người mẹ?", [
   ("Hỏi cô có cần giúp không", "Bạn muốn hỏi cô có cần chỗ trú mưa không.", None),
   ("Xin lỗi vì làm phiền", "Bạn muốn xin lỗi vì đã làm phiền.", None),
   ("Không nói gì", "Bạn muốn lặng lẽ đi qua.", None),
 ], fb="Đặt mình vào bức tranh là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Khi bị bắt gặp đang xem lén, bạn cảm thấy thế nào?", [
   ("Ngượng", "Bạn thấy ngượng, muốn quay đi.", None),
   ("Tò mò hơn", "Bạn thấy tò mò hơn về người phụ nữ.", None),
   ("Bình thường", "Bạn thấy bình thường, ai đi qua cũng sẽ nhìn.", None),
 ], fb="Cảm giác của người xem là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Đứng cạnh người đàn ông, bạn thấy người mẹ thế nào?", [
   ("Xa xôi", "Bạn thấy cô ở rất xa, bên kia dòng nước.", None),
   ("Cần được che chở", "Bạn thấy cô cần được che chở trước cơn bão.", None),
   ("Bí ẩn", "Bạn thấy cô như một bí ẩn không lại gần được.", None),
 ], fb="Đứng ở vị trí một nhân vật làm mình hiểu nhân vật hơn.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người đàn ông có thể nói một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Sắp mưa rồi", "Bạn nghe anh nói \"sắp mưa rồi\".", None),
   ("Ai đến kia", "Bạn nghe anh nói \"ai đến kia\", mắt nhìn sang trái.", None),
   ("Mình không đoán được", "Một nụ cười kín đáo thì khó đoán lời, có lẽ anh để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng người phụ nữ cúi xuống nhìn con thay vì nhìn bạn. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mình thành người ngoài cuộc", "Bạn thấy mình sẽ thành người ngoài cuộc hoàn toàn.", None),
   ("Dịu dàng hơn", "Bạn thấy bức tranh sẽ dịu dàng hơn, như một cảnh mẹ con.", None),
   ("Bớt bí ẩn", "Bạn thấy ánh mắt nhìn ra là một phần lớn của bí ẩn.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh có nhiều cách hiểu: Adam và Eva, một chuyện thần thoại, một ngụ ngôn, hay chẳng có câu chuyện nào. Bạn nghiêng về cách hiểu nào?", [
   ("Adam và Eva", "Bạn thấy người mẹ, thành phố xa và tia chớp hợp với chuyện vườn Địa Đàng.", q("Q3C.2_A")),
   ("Một câu chuyện riêng của họa sĩ", "Bạn thấy đây có thể là một chuyện riêng, không ai biết.", q("Q3C.2_B")),
   ("Không có câu chuyện nào", "Bạn thấy họa sĩ chỉ muốn vẽ một tâm trạng và một phong cảnh.", q("Q3C.2_C")),
 ], fb="Đọc cùng một cảnh theo nhiều cách là chìa khoá của bức tranh này.",
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì", "C2")),
 "Q3C.2_A": Q("Nếu là Adam và Eva, thì người đàn ông, người mẹ, đứa trẻ là ai, và tia chớp là gì. Bạn thấy cách đọc ấy có khớp không?", [
   ("Khớp", "Bạn thấy các chi tiết khớp với nhau khá chặt.", None),
   ("Có chỗ chưa khớp", "Bạn thấy vài chi tiết như cột gãy, con cò chưa giải thích được.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây vẫn chỉ là một giả thuyết.", None),
 ], fb="Theo Salvatore Settis, tia chớp là Thiên Chúa, thành phố là Thiên Đường.", d=q("Q3C.6"),
    **trig("Người dùng hỏi có phải Adam và Eva không", "C3")),
 "Q3C.2_B": Q("Một nhà thơ từng tưởng tượng người đàn ông là chính Giorgione, còn người phụ nữ là người ông yêu. Bạn thấy cách tưởng tượng ấy thế nào?", [
   ("Lãng mạn", "Bạn thấy rất lãng mạn.", None),
   ("Hợp với sự xa cách", "Bạn thấy hợp với khoảng cách giữa hai người.", None),
   ("Mình thích cách hiểu khác", "Bạn thích một cách hiểu khác, và bức tranh để ngỏ cho mọi cách.", None),
 ], fb="Bức tranh đã gợi cảm hứng cho nhiều nhà thơ, nhà văn.", d=q("Q3C.3"),
    **trig("Người dùng hỏi bức tranh xuất hiện trong văn học", "C10")),
 "Q3C.2_C": Q("Có ý kiến cho rằng Giorgione không định vẽ một chủ đề cụ thể nào. Bạn thấy một bức tranh không có câu chuyện có thể hay không?", [
   ("Có, rất hay", "Bạn thấy tâm trạng và phong cảnh đã đủ hay.", None),
   ("Mình vẫn muốn có câu chuyện", "Bạn vẫn muốn biết câu chuyện phía sau.", None),
   ("Chính điều đó làm nó hay", "Bạn thấy chính sự không rõ ràng làm nó cuốn hút.", None),
 ], fb="Sự mơ hồ là lý do bức tranh vẫn được bàn tới hôm nay.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với cách hiểu của riêng mình trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã thử đọc bức tranh như một câu đố. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi thử các cách hiểu, bức tranh có thêm lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó bí ẩn hơn", "Bạn thấy càng nghĩ càng bí ẩn, và điều đó thật thú vị.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại tia chớp", "Bạn muốn nhìn lại tia chớp, mình cùng ngẩng lên bầu trời nhé.", b("BRANCH_2C")),
 ], fb="Một câu đố không lời giải vẫn có thể làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ cho ai?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Bức tranh vẽ cảnh gì?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Hai người là ai?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("X-quang cho thấy gì?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Con cò và phong cảnh?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Bức tranh trong chiến tranh?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Bức tranh nổi tiếng thế nào?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bức tranh được vẽ cho nhà quý tộc Gabriele Vendramin, có lẽ để treo trong phòng riêng. Biết điều ấy, bạn có nhìn bức tranh khác đi không?", [
   ("Có, như một bức tranh để ngẫm", "Bạn thấy đây là tranh để một người ngắm và suy nghĩ lâu.", S4),
   ("Mình tò mò ông ấy hiểu thế nào", "Bạn tò mò người đặt vẽ hiểu bức tranh ra sao.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững dù được vẽ cho ai.", S4),
 ], fb="Có lẽ chỉ người đặt vẽ và họa sĩ biết bức tranh nói gì."),
 "Q3D.2_B": Q("Chạy trốn sang Ai Cập, thần thoại Hy Lạp, Adam và Eva, hay không có chủ đề: bạn thấy cách hiểu nào thú vị nhất?", [
   ("Adam và Eva", "Bạn thấy cách hiểu Adam và Eva thú vị nhất.", S4),
   ("Thần thoại Hy Lạp", "Bạn thấy cách hiểu thần thoại thú vị nhất.", S4),
   ("Không có chủ đề", "Bạn thấy ý tưởng 'không có chủ đề' thú vị nhất.", S4),
 ], fb="Mỗi cách hiểu là một lời mời nhìn lại bức tranh."),
 "Q3D.2_C": Q("Người đàn ông có thể là người lính, người chăn cừu, người du mục; người phụ nữ được gọi là người du mục từ năm 1530. Bạn có muốn nhìn lại họ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về người đàn ông cầm gậy nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm thông tin giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_D": Q("Dưới lớp sơn, ở chỗ người đàn ông, từng có một người phụ nữ khỏa thân khác. Bạn thấy điều đó nói gì về cách Giorgione vẽ?", [
   ("Ông vẽ mà không có kế hoạch cố định", "Bạn thấy ông như vừa vẽ vừa tìm ý.", S4),
   ("Ông đổi câu chuyện giữa chừng", "Bạn thấy ông đã đổi câu chuyện khi đang vẽ.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Những gì nằm dưới lớp sơn cũng là một phần lịch sử bức tranh."),
 "Q3D.2_E": Q("Con cò tượng trưng cho tình thương cha mẹ; phong cảnh xanh là bước đầu của tranh phong cảnh. Bạn có muốn nhìn lại thành phố và con cò không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng ra phía xa nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Những chi tiết nhỏ ở phía xa thường bị bỏ qua."),
 "Q3D.2_F": Q("Năm 1943, một giáo sư đã giấu bức tranh dưới gầm giường để tránh quân Đức. Bạn thấy câu chuyện ấy thế nào?", [
   ("Cảm động", "Bạn thấy cảm động trước người giữ gìn bức tranh.", None),
   ("Không ngờ", "Bạn không ngờ một kiệt tác từng nằm dưới gầm giường.", None),
   ("Mình muốn biết thêm", "Bạn muốn biết thêm về số phận tranh trong chiến tranh.", None),
 ], fb="Có những bức tranh còn đến hôm nay nhờ vài người dũng cảm.", d=S4),
 "Q3D.2_G": Q("Nhà thơ Byron yêu bức tranh vì ai cũng tự kể được câu chuyện của mình. Bạn có đồng ý không?", [
   ("Đồng ý", "Bạn đồng ý: chính sự mơ hồ làm nó cuốn hút.", S4),
   ("Mình thích tranh rõ ràng hơn", "Bạn thích những bức tranh kể chuyện rõ ràng hơn.", S4),
   ("Mình vừa tự kể một câu chuyện", "Bạn đã tự kể một câu chuyện trong hành trình này.", S4),
 ], fb="Một bức tranh được bàn mãi thường chạm vào điều chưa có câu trả lời."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác trong tranh để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người mẹ", "Bạn nhìn từ người mẹ: một người lạ đang nhìn mình và con.", None),
   ("Qua mắt người đàn ông", "Bạn nhìn từ người đàn ông: có điều gì đó bên trái đáng để ý hơn.", None),
   ("Qua mắt con cò", "Bạn nhìn từ con cò trên mái: hai con người nhỏ bé dưới cơn bão.", None),
   ("Qua mắt Gabriele Vendramin", "Bạn nhìn từ người đặt vẽ: một bức tranh để ngắm mãi trong phòng riêng.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác lặng im trước cơn bão ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn người đàn ông cầm gậy, mỉm cười nhìn đi nơi khác.",
  "Bạn đã gặp ánh mắt người mẹ đang cho con bú, ngẩng lên nhìn thẳng ra.",
  "Bạn nhớ tia chớp vàng nhỏ xé qua những đám mây xanh xám.",
  "Bạn đã để ý thành phố trắng vắng người, cây cầu gỗ và con cò trên mái nhà.",
  "Bạn nhớ phong cảnh xanh dịu chiếm giữa tranh, và hai cột đá gãy giữa cỏ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
