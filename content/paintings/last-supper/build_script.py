"""Kịch bản Socratic: Bữa tối cuối cùng (Leonardo da Vinci). Chạy: python content/paintings/last-supper/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Last Supper (Leonardo)"
WV = "Wikipedia (vi): Bữa ăn tối cuối cùng (Leonardo da Vinci)"
BRIEF = {
 "title_vi": "Bữa tối cuối cùng", "artist_vi": "Leonardo da Vinci", "painting_type": "religious",
 "figure_terms": "người ngồi giữa / các môn đồ",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người ngồi giữa", "short": "Người ngồi giữa",
   "keywords": ["người ở giữa", "chúa giêsu", "ở giữa", "dang tay", "bình thản", "gương mặt"]},
  {"id": "BRANCH_2B", "title": "Nhóm bên trái gần giữa", "short": "Nhóm bên trái gần giữa",
   "keywords": ["giuđa", "phêrô", "gioan", "cái túi", "con dao", "bóng tối", "bên trái"]},
  {"id": "BRANCH_2C", "title": "Các nhóm bên phải", "short": "Các nhóm bên phải",
   "keywords": ["bên phải", "giơ tay", "ngón tay", "tôma", "chỉ vào ngực", "xôn xao"]},
  {"id": "BRANCH_2D", "title": "Căn phòng và cửa sổ", "short": "Căn phòng và cửa sổ",
   "keywords": ["căn phòng", "cửa sổ", "trần nhà", "bức tường", "chiều sâu", "phối cảnh"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "phản ứng của mười hai môn đồ và sự bình thản ở giữa"},
                 "BRANCH_3B": {"title": "Người xem ngồi ở đâu", "focus": "vị trí của người xem trước chiếc bàn dài"},
                 "BRANCH_3C": {"title": "Bức tranh trong phòng ăn", "focus": "bức tranh trên tường phòng ăn của tu viện"}},
 "facts": [
  {"code": "C1", "topic": "Khoảnh khắc được vẽ", "source": W, "keywords": ["khoảnh khắc", "đang xảy ra", "chuyện gì", "nói gì", "phản bội"],
   "trigger_condition": "Hỏi bức tranh vẽ khoảnh khắc nào",
   "content": "Bức tranh vẽ bữa ăn cuối cùng của Chúa Giêsu với mười hai môn đồ, theo Tin Mừng Gioan: đúng lúc ngay sau khi Người báo rằng một người trong họ sẽ phản bội Người. Mỗi môn đồ phản ứng một kiểu, từ sửng sốt tới giận dữ."},
  {"code": "C2", "topic": "Ai đặt vẽ, vẽ ở đâu", "source": W, "keywords": ["ai đặt", "sforza", "milan", "tu viện", "ở đâu", "kích thước", "vẽ khi nào"],
   "trigger_condition": "Hỏi ai đặt vẽ, bức tranh ở đâu, vẽ khi nào",
   "content": "Leonardo da Vinci vẽ bức tranh khoảng 1495–1498 cho người bảo trợ của ông là Ludovico Sforza, Công tước Milan. Tranh phủ cả bức tường cuối phòng ăn của tu viện Santa Maria delle Grazie ở Milan, rộng khoảng 460 × 880 cm, là tác phẩm lớn nhất của Leonardo."},
  {"code": "C3", "topic": "Không phải bích họa thông thường", "source": W, "keywords": ["chất liệu", "bích họa", "fresco", "tempera", "vẽ bằng gì", "vẽ trên tường"],
   "trigger_condition": "Hỏi bức tranh được vẽ bằng chất liệu gì",
   "content": "Bích họa truyền thống phải vẽ nhanh trên lớp vữa còn ướt. Leonardo thích làm chậm và sửa nhiều, nên ông vẽ bằng màu tempera lên bức tường đá đã phủ hai lớp gesso, nhựa thông và mastic, thêm một lớp trắng chì để màu sáng hơn. Cách làm này cho phép ông sửa đi sửa lại, nhưng màu bám kém vào tường."},
  {"code": "C4", "topic": "Bốn nhóm ba người", "source": W, "keywords": ["nhóm ba", "bốn nhóm", "tên các môn đồ", "là ai", "ai ngồi đâu"],
   "trigger_condition": "Hỏi các nhân vật là ai, ngồi theo thứ tự nào",
   "content": "Mười hai môn đồ chia thành bốn nhóm ba người. Từ trái sang: Bartôlômêô, Giacôbê con ông Anphê và Anrê; rồi Giuđa, Phêrô và Gioan; ở giữa là Chúa Giêsu; tiếp theo là Tôma, Giacôbê Tiền và Philípphê; cuối cùng là Mátthêu, Tađêô và Simon. Tên các môn đồ được xác định nhờ một bản sao vẽ vào giữa thế kỷ 16."},
  {"code": "C5", "topic": "Giuđa", "source": W, "keywords": ["giuđa", "kẻ phản bội", "cái túi", "lọ muối", "bóng tối"],
   "trigger_condition": "Hỏi ai là kẻ phản bội, Giuđa ở đâu",
   "content": "Giuđa ngả người vào vùng tối, tay nắm một túi nhỏ, có thể là số bạc nhận để phản bội Thầy, hoặc gợi vai trò giữ tiền của ông. Ông làm đổ lọ muối, và là người duy nhất chống khuỷu tay lên bàn; đầu ông cũng thấp nhất tranh. Nhiều tranh trước đó tách Giuđa ngồi riêng phía bên kia bàn, Leonardo thì để ông ngồi chung."},
  {"code": "C6", "topic": "Phêrô và Gioan", "source": W, "keywords": ["phêrô", "gioan", "con dao", "người trẻ", "ghé tai"],
   "trigger_condition": "Hỏi về người cầm dao, người trẻ ngả đầu",
   "content": "Phêrô có vẻ giận dữ và dường như cầm một con dao, báo trước phản ứng dữ dội của ông khi Chúa Giêsu bị bắt. Ông nghiêng về phía Gioan, chạm vai Gioan như muốn nhờ hỏi xem ai là kẻ phản bội. Gioan, môn đồ trẻ nhất, ngả người như sắp ngất về phía Phêrô."},
  {"code": "C7", "topic": "Mọi đường đều dẫn về giữa", "source": W, "keywords": ["phối cảnh", "điểm tụ", "đường thẳng", "chiều sâu", "trung tâm"],
   "trigger_condition": "Hỏi về phối cảnh, vì sao mắt bị kéo vào giữa",
   "content": "Má phải của Chúa Giêsu nằm đúng điểm tụ, nơi mọi đường phối cảnh của căn phòng gặp nhau. Ánh mắt nhìn xuống của Người lại dẫn mắt người xem dọc theo cánh tay trái tới bàn tay và mẩu bánh trên bàn."},
  {"code": "C8", "topic": "Hư hại và phục chế", "source": W, "keywords": ["hư hại", "bong tróc", "phục chế", "mờ", "cánh cửa", "chiến tranh"],
   "trigger_condition": "Hỏi vì sao bức tranh bị mờ, hư hại",
   "content": "Tường mỏng, ẩm và cách vẽ thử nghiệm khiến tranh xuống cấp rất sớm: năm 1556, Vasari đã tả nó chỉ còn là những vết loang. Năm 1652 người ta trổ một cánh cửa xuyên qua chân tranh; năm 1943 phòng ăn trúng bom. Đợt phục chế lớn kéo dài 21 năm, từ 1978 tới 1999."},
  {"code": "C9", "topic": "Giai thoại về gương mặt Giuđa", "source": W, "certainty": "contested", "keywords": ["giai thoại", "gương mặt giuđa", "tu viện trưởng", "người mẫu"],
   "trigger_condition": "Hỏi Leonardo lấy mẫu gương mặt ở đâu",
   "content": "Tương truyền, khi bị phàn nàn là vẽ chậm, Leonardo đáp rằng ông đang tìm một gương mặt đủ gian ác cho Giuđa, và nếu không tìm được thì sẽ lấy gương mặt của chính vị tu viện trưởng đã phàn nàn. Đây là chuyện kể lại, không phải tài liệu chắc chắn."},
  {"code": "C10", "topic": "Một bên bàn, khăn kẻ sọc", "source": W, "keywords": ["một bên bàn", "khăn trải bàn", "sọc xanh", "ngồi cùng phía"],
   "trigger_condition": "Hỏi vì sao mọi người ngồi một phía bàn",
   "content": "Giống các tranh Bữa tiệc ly cùng thời, Leonardo xếp mọi người ngồi một phía bàn để không ai quay lưng về người xem. Khăn bàn trắng kẻ sọc xanh, hai màu thường gắn với người Do Thái: đây là chi tiết duy nhất trong tranh nói tới gốc gác của Chúa Giêsu và các môn đồ."},
  {"code": "C11", "topic": "Những bản sao sớm", "source": W, "keywords": ["bản sao", "bản chép", "trông như thế nào lúc đầu", "giampietrino"],
   "trigger_condition": "Hỏi bức tranh ban đầu trông thế nào",
   "content": "Hai bản sao sớm gần bằng kích thước thật, có lẽ do học trò của Leonardo vẽ, còn giữ nhiều chi tiết gốc: một của Giampietrino ở Học viện Nghệ thuật Hoàng gia London, một của Cesare da Sesto ở Thụy Sĩ. Nhờ các bản sao, người ta đoán vị trí đôi chân Chúa Giêsu, phần đã mất vì cánh cửa trổ năm 1652."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Bức tranh vẽ khoảnh khắc nào?",
                     "Ai là kẻ phản bội trong tranh?", "Vì sao bức tranh bị mờ như vậy?"],
}

S1 = {
 "Q1": Q("Hãy nhìn một lượt chiếc bàn dài, từ người ngồi đầu bên trái, qua người ở giữa, tới người cuối cùng bên phải. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Xôn xao, náo động", "Bạn bắt được nhịp của bức tranh: gần như ai cũng đang quay đầu, giơ tay hay nghiêng người.", q("Q1.1_A")),
   ("Căng thẳng", "Bạn cảm được sự căng thẳng: mười hai người như vừa nghe một điều khiến cả chiếc bàn chao đảo.", q("Q1.1_B")),
   ("Trang nghiêm", "Chiếc bàn dài, căn phòng cân đối và người ở giữa tĩnh lặng tạo nên một vẻ rất trang trọng.", q("Q1.1_C")),
   ("Buồn", "Nhiều người cũng thấy vậy: người ở giữa cúi mắt xuống, như mang một điều nặng nề trong lòng.", q("Q1.1_D")),
   ("Tò mò, muốn biết chuyện gì", "Đó là phản ứng rất tự nhiên: bức tranh như dừng lại giữa một câu chuyện đang diễn ra.", q("Q1.1_E")),
   ("Cũ và mờ", "Bạn để ý dấu vết thời gian: bề mặt tranh bong tróc và nhạt màu nhiều, và điều đó cũng có câu chuyện riêng.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng nhóm người nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác xôn xao thường đến từ những cử chỉ cụ thể. Bạn thử nhìn lại một lượt nhé: chỗ nào trông náo động nhất?", [
   ("Những bàn tay giơ lên bên phải", "Bên phải có người giơ hai tay, người chỉ ngón tay lên trời, người áp tay vào ngực.", b("BRANCH_2C")),
   ("Nhóm chụm đầu bên trái", "Bạn để ý ngay bên trái người ở giữa, ba gương mặt chụm sát nhau như đang thì thầm.", b("BRANCH_2B")),
   ("Cả hàng người như một làn sóng", "Bạn thấy các nhóm nhô lên rồi hạ xuống như những con sóng chạy dọc chiếc bàn dài.", b("BRANCH_2E"), CL),
   ("Sự đối lập với người ở giữa", "Chung quanh náo động, còn người ở giữa lại tĩnh lặng: chính sự trái ngược ấy làm cả bàn như rung lên.", b("BRANCH_2A")),
 ], fb="Mình cùng tìm xem sự náo động ấy bắt đầu từ đâu nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Căng thẳng là thứ rất khó vẽ, vì nó nằm ở giữa con người với nhau. Theo bạn, điều gì tạo ra nó rõ nhất?", [
   ("Gương mặt những người gần giữa", "Bạn thấy những người ngồi sát người ở giữa có gương mặt căng nhất bàn, như đang nín thở.", b("BRANCH_2B")),
   ("Những cử chỉ dồn dập bên phải", "Bạn thấy cả nhóm bên phải như đang dồn hỏi: tay giơ lên, người chồm tới phía trước.", b("BRANCH_2C")),
   ("Sự im lặng của người ở giữa", "Một người im lặng giữa đám đông xôn xao có thể là nguồn căng thẳng lớn nhất.", b("BRANCH_2A")),
   ("Ánh sáng và bóng tối", "Có người ngồi trong vùng tối, có người đón sáng: ánh sáng cũng đang kể chuyện.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi sự căng thẳng ấy dày nhất nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Vẻ trang nghiêm thường đến từ trật tự. Với bạn, điều gì làm bức tranh trông trang trọng?", [
   ("Căn phòng cân đối", "Trần kẻ ô, tường hai bên, ba ô cửa: căn phòng như một sân khấu được dựng rất ngay ngắn.", b("BRANCH_2D")),
   ("Người ở giữa như tâm điểm", "Bạn thấy người ở giữa ngồi yên như trục của cả bức tranh, mọi thứ khác xoay quanh.", b("BRANCH_2A")),
   ("Chiếc bàn dài nằm ngang", "Bạn để ý chiếc bàn dài nằm ngang, một đường thẳng mang lại cảm giác vững vàng như một bệ thờ.", b("BRANCH_2D")),
   ("Cách chia nhóm cân xứng", "Bạn thấy hai bên người ở giữa đều có hai nhóm người, một bố cục như được tính toán kỹ.", b("BRANCH_2E")),
 ], fb="Mình cùng xem trật tự ấy được dựng nên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Đôi khi nỗi buồn trong tranh không đến từ nước mắt mà từ một dáng người. Bạn thử lần theo cảm giác ấy nhé: nó đến từ đâu?", [
   ("Đôi mắt nhìn xuống của người ở giữa", "Ánh mắt cúi xuống, gương mặt nghiêng: người ở giữa như đang chấp nhận một điều gì.", b("BRANCH_2A")),
   ("Người trẻ ngả đầu bên trái", "Ngay cạnh người ở giữa có một người trẻ nghiêng đầu, hai tay đan lại, trông rất buồn.", b("BRANCH_2B")),
   ("Màu tranh nhạt và cũ", "Màu đã phai nhiều, như chính thời gian cũng phủ lên bức tranh một nỗi buồn.", b("BRANCH_2E")),
   ("Khoảng trống quanh người ở giữa", "Bạn để ý khoảng trống hai bên người ở giữa, khiến người ấy như ngồi một mình giữa đám đông.", b("BRANCH_2A")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Bức tranh như dừng lại đúng lúc một chuyện vừa xảy ra. Bạn muốn bắt đầu tìm manh mối từ đâu?", [
   ("Từ người ở giữa", "Bạn chọn bắt đầu từ người ở giữa, người có lẽ vừa nói ra điều gì đó, mình cùng nhìn kỹ nhé.", b("BRANCH_2A")),
   ("Từ những người phản ứng mạnh nhất", "Bạn chọn những người phản ứng mạnh nhất, nhóm bên phải với những cử chỉ rất rõ, mình cùng xem nhé.", b("BRANCH_2C")),
   ("Từ người đang lùi vào bóng tối", "Bạn để ý người ngả ra sau vào vùng tối ở bên trái, một chi tiết rất đáng để nhìn kỹ.", b("BRANCH_2B")),
   ("Từ đồ vật trên bàn", "Bạn chọn đồ vật trên bàn: bánh, đĩa, ly, cả một lọ muối đổ, chúng cũng có thể kể chuyện.", b("BRANCH_2D")),
 ], fb="Đọc tranh như đọc một vụ án nhỏ: mỗi chi tiết là một manh mối.", condition="Q1 == E"),
 "Q1.1_F": Q("Bức tranh đã trải qua hơn năm trăm năm. Khi thấy bề mặt cũ và mờ, bạn muốn nhìn vào điều gì?", [
   ("Những chỗ còn rõ nhất", "Gương mặt và bàn tay ở giữa tranh vẫn đọc được khá rõ, mình bắt đầu từ đó nhé.", b("BRANCH_2A")),
   ("Chỗ bị hỏng nặng nhất", "Phần chân tranh ở giữa có một mảng hình vòm bị mất hẳn, mình sẽ nhắc tới nó sau.", b("BRANCH_2D")),
   ("Màu sắc còn lại", "Dù phai, vẫn còn những mảng đỏ, xanh, vàng đất: mình cùng nhìn bảng màu nhé.", b("BRANCH_2E"), CL),
   ("Vì sao tranh lại hỏng", "Bạn tò mò vì sao tranh lại hỏng, mình cùng nhìn kỹ những vết thời gian trên bề mặt trước nhé.", b("BRANCH_2E")),
 ], fb="Một bức tranh cũ vẫn kể được rất nhiều nếu mình nhìn đủ chậm.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người ngồi chính giữa", "Bạn chọn người ngồi chính giữa, mình cùng nhìn gần người ở giữa bàn nhé.", b("BRANCH_2A")),
   ("Ba người sát bên trái", "Bạn chọn ba người sát bên trái, mình cùng nhìn nhóm người chụm đầu ấy nhé.", b("BRANCH_2B")),
   ("Nửa bên phải của bàn", "Bạn chọn nửa bên phải, mình cùng nhìn các nhóm đang giơ tay nhé.", b("BRANCH_2C")),
   ("Căn phòng phía sau", "Bạn chọn căn phòng phía sau, mình cùng nhìn trần nhà và các ô cửa sổ nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn muốn lùi lại một bước, mình cùng nhìn cách mười ba người được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh đông người.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gần người ngồi chính giữa bàn nhé. Ở Người, điều gì giữ mắt bạn lại đầu tiên?", [
   ("Gương mặt cúi xuống", "Gương mặt nghiêng, mắt nhìn xuống: đây là một trong những gương mặt yên lặng nhất tranh.", q("Q2A.2_A")),
   ("Hai cánh tay dang ra", "Bạn để ý hai cánh tay mở ra trên mặt bàn, một tay ngửa, một tay úp, rất có chủ ý.", q("Q2A.2_B")),
   ("Hình dáng như một tam giác", "Đầu ở đỉnh, hai tay làm hai cạnh: dáng ngồi tạo thành một hình tam giác vững chãi.", q("Q2A.2_C")),
   ("Ô cửa sáng phía sau", "Ô cửa sổ lớn sau lưng Người sáng rực, như một vầng sáng không cần vẽ hào quang.", q("Q2A.2_D")),
 ], fb="Người ở giữa là trục của cả bức tranh, mỗi phần nơi Người lại kể một điều khác."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào gương mặt người ở giữa, đôi mắt khép hờ, đầu hơi nghiêng. Gương mặt ấy gợi cho bạn cảm giác gì?", [
   ("Bình thản", "Bạn thấy sự bình thản: giữa cả bàn xôn xao, gương mặt này là chỗ duy nhất lặng yên.", None),
   ("Buồn bã", "Bạn đọc thấy nỗi buồn trong ánh mắt cúi xuống và khóe miệng hơi trễ.", None),
   ("Cam chịu, chấp nhận", "Bạn đọc thấy sự cam chịu, như người ấy đã biết trước điều sắp xảy ra và không chống lại.", None),
   ("Mệt mỏi", "Bạn thấy sự mệt mỏi trong cái đầu nghiêng và đôi mắt khép hờ.", None),
   ("Khó nói", "Khó gọi tên cũng là dấu hiệu gương mặt này có nhiều lớp cảm xúc chồng lên nhau.", None),
 ], fb="Gương mặt ở giữa được đọc theo rất nhiều cách khác nhau qua năm thế kỷ.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bây giờ bạn thử so gương mặt ấy với những gương mặt ngay hai bên. Sự khác nhau lớn nhất là gì?", [
   ("Người ở giữa yên, hai bên động", "Bạn thấy sự tĩnh lặng ở giữa làm sự náo động hai bên càng mạnh hơn.", None),
   ("Người ở giữa không nhìn ai", "Bạn để ý mọi người nhìn nhau, nhìn về giữa, còn người ở giữa thì không nhìn ai cả.", None),
   ("Người ở giữa sáng hơn", "Bạn thấy gương mặt ở giữa nằm trên nền cửa sổ sáng, nổi hẳn lên so với hai bên.", None),
   ("Mình chưa thấy khác nhiều", "Không sao, bạn thử nhìn đôi mắt: hai bên nhiều người mở mắt to, còn ở giữa mắt khép hờ.", None),
 ], fb="So sánh với hàng xóm là cách nhanh nhất để thấy một gương mặt đặc biệt ở đâu.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hết những người hai bên, chỉ để lại người ở giữa trên màn hình rồi đó. Cảm giác của bạn có còn như cũ không?", [
   ("Vẫn như cũ", "Vậy là gương mặt và dáng ngồi tự nó đã mang phần lớn cảm xúc của bức tranh.", q("Q2A.5_A")),
   ("Khác đi, kém mạnh hơn", "Bạn nhận ra phản ứng của mọi người xung quanh đang làm sự yên lặng ở giữa vang lên mạnh hơn.", q("Q2A.5_A")),
   ("Không chắc", "Không chắc cũng dễ hiểu, vì bức tranh được dựng như một khối liền, khó tách riêng một người.", q("Q2A.5_A")),
 ], fb="Che bớt một phần là cách để biết mỗi phần của bức tranh đang làm gì."),
 "Q2A.5_A": Q("Nếu phải đặt cho gương mặt người ở giữa một từ, bạn chọn từ nào?", [
   ("Lặng lẽ", "Bạn chọn “lặng lẽ”, một từ hợp với người im giữa tiếng ồn, như tâm của cơn bão.", None),
   ("Thấu hiểu", "Bạn chọn “thấu hiểu”, một từ hợp với dáng của người như đã biết hết mọi chuyện.", None),
   ("Cô đơn", "Bạn chọn “cô đơn”, một từ hợp với khoảng trống quanh người ấy, dù xung quanh đông người.", None),
   ("Dịu dàng", "Bạn chọn “dịu dàng”, một từ hợp với những đường nét mềm và cái nghiêng đầu nhẹ.", None),
 ], fb="Đặt tên cho một gương mặt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn kỹ hai bàn tay của người ở giữa: tay phải úp xuống, tay trái ngửa lên. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("Như đang trao đi", "Bạn thấy bàn tay ngửa trên mặt bàn giống một cử chỉ trao đi, mở lòng.", None),
   ("Như đang chỉ vào thứ gì đó", "Bạn thấy hai tay hướng về những thứ trên bàn, như đang chỉ ra điều gì.", None),
   ("Như đang buông xuôi", "Bạn thấy hai tay đặt nhẹ, không nắm, không giữ: một dáng buông xuôi.", None),
   ("Mình chưa để ý", "Không sao, bàn tay khá nhỏ trong bức tranh lớn; bạn thử nhìn hai bên mặt bàn trước người ở giữa nhé.", None),
 ], fb="Bàn tay thường nói ra điều mà gương mặt giữ lại.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Mình thử lần theo một đường: từ đôi mắt nhìn xuống, dọc cánh tay trái, tới bàn tay và những gì trên bàn. Mắt bạn dừng lại ở đâu?", [
   ("Ở mẩu bánh trước mặt", "Bạn để mắt dừng ở mẩu bánh trước mặt, nơi ánh mắt và cánh tay như cùng dẫn tới.", None),
   ("Ở ly rượu", "Bạn dừng ở ly rượu gần tay người ở giữa, một vật nhỏ mà rất dễ gây chú ý.", None),
   ("Ở bàn tay của người bên cạnh", "Bạn để ý gần đó còn có những bàn tay khác cũng đang với về phía bàn.", None),
   ("Mình chưa thấy đường nào", "Không sao, bạn thử bắt đầu từ mí mắt khép hờ rồi đi chậm xuống theo vai và cánh tay nhé.", None),
 ], fb="Họa sĩ có thể dẫn mắt người xem đi như dẫn đường, chỉ bằng ánh nhìn và cánh tay.", d=q("Q2A.4_B"),
    **trig("Người dùng hỏi về ánh mắt, cánh tay dẫn tới đâu", "C7")),
 "Q2A.4_B": Q("Bên trái Người, cũng có một bàn tay khác đang với về phía bánh trên bàn. Hai bàn tay cùng hướng về một chỗ khiến bạn nghĩ gì?", [
   ("Có điều gì sắp lộ ra", "Bạn thấy hai bàn tay cùng tìm về một chỗ là chi tiết đáng ngờ, như một manh mối.", None),
   ("Chỉ là bữa ăn bình thường", "Bạn đọc đó là những người đang dùng bữa bình thường, tay với ra lấy bánh.", None),
   ("Mình muốn biết đó là tay ai", "Bạn muốn biết đó là tay ai, mình cùng nhìn nhóm người bên trái nhé.", None),
 ], fb="Những bàn tay gần nhau trên bàn ăn có thể kể cả một câu chuyện.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết bàn tay ấy là của ai", b("BRANCH_2B"))),
 "Q2A.2_C": Q("Bạn thử vẽ trong đầu một đường từ đỉnh đầu người ở giữa xuống hai bàn tay. Hình bạn nhận được trông thế nào?", [
   ("Một tam giác vững vàng", "Bạn thấy một hình tam giác hiện ra: đáy rộng, đỉnh cao, như một ngọn núi nhỏ.", None),
   ("Một kim tự tháp", "Bạn thấy một kim tự tháp: vững, nặng và không lay chuyển giữa đám đông.", None),
   ("Không thấy hình gì rõ", "Không sao, bạn thử nhìn từ đầu xuống tay trái, rồi từ đầu xuống tay phải, sẽ thấy hai cạnh hiện ra.", None),
 ], fb="Những hình khối đơn giản ẩn trong dáng người thường quyết định cảm giác của cả bức tranh.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Các môn đồ hai bên thì nghiêng ngả, chồm tới, ngả ra. Một hình tam giác đứng yên ở giữa đám đông ấy làm bạn cảm thấy thế nào?", [
   ("Vững chãi giữa hỗn loạn", "Bạn thấy một điểm tựa yên ở giữa giữ cho cả bức tranh không bị đổ.", None),
   ("Tách biệt khỏi mọi người", "Hình khối đóng kín làm Người như ở một thế giới khác với những người quanh mình.", None),
   ("Như mắt của cơn bão", "Bạn có một liên tưởng rất hay: lặng ở giữa, xoáy mạnh ở quanh, như mắt của cơn bão.", None),
   ("Mình không chắc", "Câu hỏi này không dễ, mình cứ giữ lại; bạn thử nhìn lại hai bên người ở giữa khi đi tiếp nhé.", None),
 ], fb="Đặt cái tĩnh giữa cái động là một trong những lựa chọn mạnh nhất của bố cục này.", d=b("BRANCH_3A")),
 "Q2A.2_D": Q("Sau lưng người ở giữa là ô cửa sổ lớn nhất, sáng nhất. Ô cửa ấy làm gì cho gương mặt của Người?", [
   ("Làm gương mặt nổi bật", "Bạn thấy đầu tối trên nền sáng, nên mắt người xem bị kéo thẳng vào gương mặt ấy.", None),
   ("Tạo một vầng sáng như hào quang", "Bạn thấy ô cửa sáng phía sau đầu như một vầng hào quang, dù không có vòng sáng nào được vẽ thêm.", None),
   ("Mở ra thế giới bên ngoài", "Qua ô cửa thấy trời và cảnh vật: một khoảng thoáng sau lưng căn phòng chật.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nheo mắt lại, ô cửa sau lưng người ở giữa sẽ hiện ra như mảng sáng nhất.", None),
 ], fb="Đôi khi một ô cửa làm được điều mà vòng hào quang vàng làm trong những bức tranh khác.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Trong bức tranh không có ai mang vòng hào quang. Theo bạn, vì sao họa sĩ chọn không vẽ hào quang?", [
   ("Để mọi người trông như người thật", "Bạn thấy không có hào quang, các nhân vật giống những con người thật đang ngồi ăn.", b("BRANCH_3B")),
   ("Vì ánh sáng cửa sổ đã đủ", "Bạn thấy ánh sáng tự nhiên từ ô cửa đã làm thay việc của hào quang, theo một cách kín đáo hơn.", b("BRANCH_3A")),
   ("Mình muốn nhìn lại căn phòng", "Bạn muốn nhìn lại căn phòng, mình cùng nhìn trần nhà và các ô cửa nhé.", b("BRANCH_2D")),
 ], fb="Một chi tiết bị bỏ đi đôi khi cũng nói nhiều như một chi tiết được thêm vào."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn nhóm ba người ngay bên trái người ở giữa nhé. Họ chụm sát vào nhau. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Người ngả vào vùng tối", "Bạn để ý một người ngả hẳn ra sau, gương mặt chìm trong bóng, rất khác những người còn lại.", q("Q2B.2_A")),
   ("Người ghé sát tai người khác", "Bạn để ý người tóc bạc chồm tới, như đang thì thầm một câu hỏi vào tai người bên cạnh.", q("Q2B.2_B")),
   ("Người trẻ nghiêng đầu", "Bạn để ý người trẻ nghiêng đầu, hai tay đan lại, gương mặt rất buồn.", q("Q2B.2_C")),
   ("Chiếc túi nhỏ trong tay", "Bạn để ý một bàn tay nắm chặt chiếc túi nhỏ, chi tiết bé mà rất đáng nhìn kỹ.", q("Q2B.2_A")),
 ], fb="Nhóm ba người này là nơi câu chuyện của bức tranh dày đặc nhất."),
 "Q2B.2_A": Q("Mình đã phóng to nhóm ba người bên trái trên màn hình rồi đó. Bạn thử nhìn kỹ người đang ngả vào bóng tối: tay nắm chiếc túi nhỏ, khuỷu tay chống lên bàn. Người ấy trông như thế nào?", [
   ("Giật mình, chột dạ", "Bạn thấy dáng giật mình: ngả người ra sau đột ngột như người vừa bị chạm đúng điều đang giấu.", None),
   ("Lén lút", "Bạn thấy vẻ lén lút: ngồi trong bóng tối, tay giữ chặt chiếc túi.", None),
   ("Bình thường như mọi người", "Bạn thấy người ấy cũng chỉ đang phản ứng như những người khác quanh bàn.", None),
   ("Mình không rõ", "Không sao, gương mặt trong bóng khó đọc; bạn thử nhìn cánh tay và chiếc túi nhỏ nhé.", None),
 ], fb="Người ngồi trong bóng tối là người được nhiều người xem tìm kiếm nhất trong bức tranh này.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi kẻ phản bội là ai, người cầm túi", "C5")),
 "Q2B.3_A": Q("Người ấy là người duy nhất chống khuỷu tay lên bàn, và đầu thấp nhất trong cả hàng người. Bạn nghĩ hai chi tiết đó nói gì?", [
   ("Người ấy khác với tất cả", "Bạn thấy một tư thế không giống ai, khiến người ấy tách khỏi nhóm dù ngồi rất gần.", None),
   ("Người ấy đang co mình lại", "Bạn thấy người ấy đang co mình lại: đầu hạ thấp, khuỷu tay chống, như đang phòng thủ.", None),
   ("Chỉ là ngẫu nhiên", "Bạn thấy đó chỉ là một tư thế ngồi tình cờ, như bao người khác trong bữa ăn.", None),
   ("Mình chưa thấy điều đó", "Không sao, bạn thử vẽ trong đầu một đường ngang qua các đỉnh đầu, sẽ thấy một chỗ trũng xuống.", None),
 ], fb="Họa sĩ có thể nói ai là ai mà không cần viết tên, chỉ bằng độ cao của một cái đầu.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nhiều bức tranh cùng đề tài thời trước đặt kẻ phản bội ngồi riêng phía bên kia bàn. Ở đây người ấy ngồi chung với mọi người. Bạn thấy lựa chọn này thế nào?", [
   ("Đáng sợ hơn", "Kẻ phản bội ngồi ngay giữa bạn bè, khó nhận ra hơn: điều đó còn đáng sợ hơn.", None),
   ("Thật hơn", "Bạn thấy cách sắp xếp ấy thật hơn: ngoài đời, người phản bội không ngồi riêng một góc để ai cũng thấy.", None),
   ("Khó hiểu hơn", "Bạn thấy khó hiểu hơn: không tách riêng thì người xem phải tự tìm, và có người không nhận ra.", None),
 ], fb="Đặt kẻ phản bội ngồi chung là một lựa chọn táo bạo khiến bức tranh như một câu đố.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao Giuđa không ngồi riêng", "C5")),
 "Q2B.2_B": Q("Người tóc bạc đang chồm tới, một tay chạm vai người trẻ. Theo bạn, ông ấy đang làm gì?", [
   ("Hỏi nhỏ một điều gì", "Bạn thấy ông ghé tai, chạm vai, rất giống người muốn hỏi riêng mà không để cả bàn nghe.", None),
   ("Giục người khác lên tiếng", "Bạn nghĩ ông đang nhờ người trẻ hỏi giúp một câu, vì người ấy ngồi gần người ở giữa hơn.", None),
   ("Đang tức giận", "Bạn thấy dáng chồm tới mạnh mẽ cũng có thể là một cơn giận khó kìm.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình nhìn thêm bàn tay còn lại của ông nhé.", None),
 ], fb="Một cái chạm vai có thể là một câu hỏi không thành tiếng.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi người tóc bạc là ai", "C6")),
 "Q2B.3_B": Q("Bạn thử tìm bàn tay còn lại của người tóc bạc, nằm khuất sau lưng người bên cạnh. Ông ấy đang cầm gì?", [
   ("Một con dao", "Bạn thấy ở bàn tay khuất ấy một con dao, một vật lạ giữa bữa ăn đáng để giữ lại trong đầu.", None),
   ("Mình không thấy rõ", "Không sao, bàn tay ấy khá khuất và tranh đã mờ; bạn thử nhìn ngay sau lưng người ngả vào bóng tối nhé.", None),
   ("Một mẩu bánh", "Bạn thấy một mẩu bánh, cách đọc rất tự nhiên khi mọi người đang ngồi ăn.", None),
 ], fb="Những thứ cầm trong tay, dù nhỏ, thường được họa sĩ cài vào như một lời báo trước.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết thêm về Phêrô và con dao", b("BRANCH_3D"))),
 "Q2B.2_C": Q("Người trẻ nghiêng đầu sang một bên, mắt nhắm, hai tay đan vào nhau. Bạn đọc thấy gì ở người ấy?", [
   ("Đau buồn", "Bạn đọc thấy nỗi đau lòng trong hai tay đan chặt và cái đầu nghiêng.", None),
   ("Như sắp ngất", "Bạn thấy dáng ngả nghiêng ấy giống người choáng váng sắp ngất.", None),
   ("Lặng lẽ chấp nhận", "Bạn thấy người trẻ là người duy nhất trong nhóm không phản đối, chỉ lặng im chấp nhận.", None),
   ("Mình chưa rõ", "Thử so người ấy với người ở giữa: hai gương mặt có điều gì giống nhau không?", None),
 ], fb="Người trẻ nhất bàn mang một nỗi buồn rất khác với sự náo động xung quanh.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Người trẻ nghiêng về bên trái, còn người ở giữa nghiêng về bên phải. Giữa họ hở ra một khoảng trống hình chữ V. Bạn thấy khoảng trống ấy thế nào?", [
   ("Như một vết nứt", "Bạn thấy khoảng trống như một vết nứt vừa mở ra, chia hai người vốn gần gũi nhất.", None),
   ("Làm người ở giữa nổi bật", "Bạn thấy khoảng trống sáng làm khung riêng cho gương mặt ở giữa.", None),
   ("Mình không để ý trước đó", "Giờ để ý rồi, bạn thử xem chữ V ấy có dẫn mắt xuống mặt bàn không nhé.", None),
 ], fb="Khoảng trống trong tranh không trống: nó cũng là một hình, và nó cũng kể chuyện.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn sang nửa bên phải của bàn nhé, nơi hai nhóm ba người đang phản ứng rất mạnh. Điều gì thu hút bạn đầu tiên?", [
   ("Ngón tay chỉ lên trời", "Một người giơ ngón trỏ lên sát mặt người ở giữa, như đang hỏi một câu gay gắt.", q("Q2C.2_A")),
   ("Người dang rộng hai tay", "Bạn để ý một người dang tay rộng, mắt mở to, như vừa bị sốc.", q("Q2C.2_B")),
   ("Người áp tay vào ngực", "Bạn để ý một người đứng dậy, hai tay áp vào ngực, như muốn nói “không phải tôi chứ?”.", q("Q2C.2_C")),
   ("Ba người cuối hàng quay vào nhau", "Bạn để ý ba người cuối bàn quay vào nhau, như đang hỏi nhau chuyện gì vừa xảy ra.", q("Q2C.2_D")),
 ], fb="Nửa bên phải là một dàn đồng ca của những bàn tay, mỗi bàn tay một câu hỏi."),
 "Q2C.2_A": Q("Mình đã phóng to ngón tay đang chỉ thẳng lên ngay cạnh đầu người ở giữa trên màn hình rồi đó. Cử chỉ ấy gợi cho bạn điều gì?", [
   ("Một câu hỏi gay gắt", "Bạn thấy ngón tay giơ lên sát mặt như đang đòi hỏi một câu trả lời rõ ràng.", None),
   ("Một lời thề", "Bạn thấy giơ ngón tay lên trời cũng có thể như đang thề thốt điều gì.", None),
   ("Sự nghi ngờ", "Một ngón tay giơ lên có thể là dấu hiệu của người khó tin vào điều vừa nghe.", None),
   ("Mình không để ý", "Không sao, ngón tay ấy ở rất gần đầu người ở giữa; bạn thử tìm ngay bên phải mái tóc người ấy nhé.", None),
 ], fb="Một ngón tay giơ lên có thể mang nhiều nghĩa, và có lẽ họa sĩ muốn ta tự nghĩ.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Ngón tay ấy nằm rất gần gương mặt người ở giữa nhưng Người không hề nhìn lên. Bạn thấy sự đối lập này thế nào?", [
   ("Làm người ở giữa càng bình thản", "Bạn thấy bị chất vấn sát mặt mà vẫn lặng yên, nên sự bình thản ở giữa càng rõ.", None),
   ("Như hai thế giới khác nhau", "Bạn thấy một bên hỏi dồn, một bên lặng im, như họ không ở cùng một khoảnh khắc.", None),
   ("Rất căng thẳng", "Bạn thấy khoảng cách gần như vậy làm không khí căng như dây đàn.", None),
 ], fb="Đặt hai thái độ trái ngược sát nhau là cách họa sĩ tạo sức căng.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Người dang rộng hai tay, mắt mở to, ngả người ra sau. Bạn đặt tên cho phản ứng ấy là gì?", [
   ("Sửng sốt", "Hai tay bật ra, người lùi lại: rất giống người vừa nghe một tin không thể tin.", None),
   ("Phẫn nộ", "Bạn đọc thấy một sự phẫn nộ không nói thành lời trong đôi tay bật ra.", None),
   ("Sợ hãi", "Bạn thấy ngả ra sau là cử chỉ của người muốn tránh xa một điều đáng sợ.", None),
   ("Khó nói", "Khó gọi tên cũng dễ hiểu, vì một cử chỉ lớn có thể chứa nhiều cảm xúc cùng lúc.", None),
 ], fb="Leonardo cố ý cho mỗi người một kiểu phản ứng khác nhau để cả bàn không ai giống ai.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Bạn thử đếm xem trong bức tranh có bao nhiêu kiểu cử chỉ tay khác nhau. Bạn thấy chúng giống hay khác nhau nhiều?", [
   ("Khác nhau rất nhiều", "Gần như mỗi người một cử chỉ: chỉ, dang, áp ngực, đan tay, nắm túi, chồm tới.", None),
   ("Có vài kiểu lặp lại", "Bạn để ý một số cử chỉ được nhắc lại ở các nhóm, như những nhịp lặp trong một bản nhạc.", None),
   ("Mình chưa đếm được", "Không sao, bạn thử đi từ trái sang phải, mỗi lần dừng ở một đôi tay nhé.", None),
 ], fb="Những bàn tay trong tranh này được nghiên cứu như một cuốn từ điển của cử chỉ.", d=q("Q2C.4_B")),
 "Q2C.4_B": Q("Mình đã phóng to dãy bàn tay ở nửa bên phải mặt bàn trên màn hình rồi đó. Nhìn riêng những bàn tay, bàn tay nào nói nhiều nhất với bạn?", [
   ("Bàn tay dang rộng", "Bạn chọn đôi tay bật ra hai bên, cử chỉ lớn nhất dãy, như một tiếng kêu không thành lời.", None),
   ("Bàn tay chìa về phía giữa", "Bạn để ý những bàn tay ngửa ra, hướng về người ở giữa, như đang xin một lời giải thích.", None),
   ("Bàn tay để yên trên bàn", "Bạn để ý vài bàn tay vẫn nằm yên giữa bao nhiêu cử động, như chủ nhân của chúng còn đang sững sờ.", None),
   ("Mình không chắc", "Không sao, bạn thử đi từ người ở giữa ra cuối bàn, dừng ở từng đôi tay một nhé.", None),
 ], fb="Tách riêng những bàn tay cho thấy chúng kể được bao nhiêu điều mà không cần gương mặt.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Người áp hai tay vào ngực, hơi cúi về phía người ở giữa. Bạn nghĩ người ấy đang nói gì?", [
   ("Không phải con chứ?", "Bạn nghe người ấy hỏi “không phải con chứ?”, áp tay vào ngực như đang tự minh oan.", None),
   ("Con xin thề trung thành", "Bạn nghe một lời thề trung thành, cử chỉ như xuất phát từ trái tim.", None),
   ("Xin Thầy giải thích", "Bạn nghe một lời xin giải thích, người ấy cúi về phía trước như đang chờ câu trả lời.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mỗi người xem có thể nghe một câu khác từ cử chỉ ấy.", None),
 ], fb="Đặt lời cho một cử chỉ là cách mình bước vào câu chuyện của nhân vật.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Nếu cả mười hai người đều có thể đang tự hỏi 'có phải mình không', bạn nghĩ điều đó nói gì về khoảnh khắc này?", [
   ("Ai cũng thấy mình có thể sai", "Một câu nói làm mọi người phải tự nhìn lại mình: đó là sức nặng của khoảnh khắc.", None),
   ("Không ai tin ai nữa", "Bạn thấy một lời báo trước đủ làm lung lay sự tin tưởng của cả bàn.", None),
   ("Mọi người đều sợ", "Bạn thấy nỗi sợ bị nghi ngờ lan khắp chiếc bàn dài.", None),
 ], fb="Một câu nói ngắn có thể biến một bữa ăn thành cuộc tự vấn của mười hai con người.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi người ở giữa vừa nói gì", "C1")),
 "Q2C.2_D": Q("Ba người ở cuối bàn bên phải quay vào nhau, tay chìa về phía người ở giữa. Họ trông như đang làm gì?", [
   ("Hỏi nhau xem chuyện gì xảy ra", "Bạn thấy họ như những người ngồi xa nhất, chưa nghe rõ, đang quay sang hỏi nhau.", None),
   ("Tranh luận", "Bạn thấy những bàn tay chìa ra như đang lý lẽ với nhau.", None),
   ("Chỉ về phía người ở giữa", "Bạn thấy mọi bàn tay hướng về giữa, như kéo câu chuyện quay lại nơi bắt đầu.", None),
 ], fb="Nhóm ngồi xa nhất cho thấy tin tức đang lan dần dọc chiếc bàn như một làn sóng.", d=q("Q2C.3_D")),
 "Q2C.3_D": Q("Người ngồi gần giữa phản ứng mạnh, người ngồi xa thì hỏi nhau. Bạn có thấy như một làn sóng lan từ giữa ra hai đầu bàn không?", [
   ("Có, rất rõ", "Bạn thấy như một hòn đá rơi ở giữa và những vòng sóng lan ra hai đầu bàn.", None),
   ("Mình thấy giống tiếng vọng hơn", "Bạn thấy giống tiếng vọng hơn: lời nói vang lên ở giữa rồi dội lại ở hai đầu.", None),
   ("Mình chưa thấy", "Không sao, bạn thử nhìn hai đầu bàn rồi nhìn vào giữa, so độ mạnh của cử chỉ nhé.", None),
 ], fb="Nhìn chuyển động lan ra như sóng là nhìn thấy thời gian trong một bức tranh đứng yên.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn lên căn phòng phía sau và phía trên bàn ăn nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Trần nhà kẻ ô", "Bạn để ý trần nhà kẻ ô chạy sâu vào trong, như kéo mắt mình về phía trước.", q("Q2D.2_A")),
   ("Ba ô cửa sổ", "Bạn để ý ba ô cửa ở bức tường cuối phòng, ô giữa lớn và sáng nhất.", q("Q2D.2_B")),
   ("Những tấm thảm trên tường", "Bạn để ý hai bên tường treo những tấm thảm sẫm màu xếp hàng đều đặn.", q("Q2D.2_A")),
   ("Đồ vật trên mặt bàn", "Bạn để ý mặt bàn: bánh, đĩa, ly, một lọ muối, cả một bữa ăn được bày biện.", q("Q2D.2_C")),
 ], fb="Căn phòng là sân khấu, và sân khấu này được dựng rất kỹ."),
 "Q2D.2_A": Q("Bạn thử lấy ngón tay dò theo các đường của trần nhà và mép tường hai bên. Những đường ấy chạy về đâu?", [
   ("Về giữa bức tranh", "Bạn thấy các đường ấy dồn về giữa, quanh đầu người ngồi chính giữa.", None),
   ("Về ô cửa sổ", "Bạn thấy các đường chạy về phía ô cửa sổ giữa, ngay sau lưng người ở giữa.", None),
   ("Chạy song song", "Bạn thấy chúng như song song; bạn thử dò thêm một đường trên trần và một đường mép tường, xem chúng có xích lại gần nhau không nhé.", None),
   ("Mình không thấy rõ", "Không sao, trần nhà đã mờ; bạn thử dò theo mép trên của những tấm thảm hai bên tường nhé.", None),
 ], fb="Những đường thẳng của căn phòng là những mũi tên vô hình chỉ vào trung tâm.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về phối cảnh, các đường hội tụ", "C7")),
 "Q2D.3_A": Q("Mọi đường thẳng của căn phòng gặp nhau ở gần đầu người ngồi giữa. Bạn nghĩ họa sĩ muốn đạt được điều gì?", [
   ("Kéo mắt người xem vào giữa", "Bạn thấy dù nhìn ở đâu, mắt mình cũng bị dẫn dần về người ở giữa.", None),
   ("Làm căn phòng có chiều sâu", "Bạn thấy các đường dồn về một chỗ làm căn phòng như nối dài sâu vào bức tường.", None),
   ("Cả hai điều ấy", "Bạn thấy cả hai cùng lúc: vừa có chiều sâu, vừa có một tâm điểm.", None),
 ], fb="Phối cảnh thời Phục Hưng không chỉ để giống thật, mà còn để dẫn dắt ánh nhìn.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Ba ô cửa ở cuối phòng mở ra một khung cảnh xa. Bạn nhìn thấy gì qua những ô cửa ấy?", [
   ("Bầu trời và núi đồi", "Bạn thấy qua ô cửa thấp thoáng trời sáng và những dãy đồi xa.", None),
   ("Chỉ thấy một mảng sáng", "Bạn thấy ô cửa chỉ còn là một mảng sáng, vì tranh đã mờ nhiều ở chỗ ấy.", None),
   ("Một thế giới yên bình bên ngoài", "Bạn thấy bên ngoài yên ả, trái ngược với sự xôn xao bên trong căn phòng.", None),
 ], fb="Những ô cửa mở ra thế giới bên ngoài làm căn phòng kín bớt ngột ngạt.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Có ba ô cửa, và các môn đồ cũng chia thành bốn nhóm ba người. Bạn có nghĩ những con số này là tình cờ?", [
   ("Có lẽ là cố ý", "Bạn nghĩ con số ba lặp lại có lẽ là cố ý: ba ô cửa, những nhóm ba người.", None),
   ("Có lẽ là tình cờ", "Bạn nghĩ có thể đó chỉ là cách sắp xếp cho cân đối.", None),
   ("Mình không chắc", "Bạn giữ câu hỏi mở, vì trên tranh không có lời giải thích nào cho những con số ấy.", None),
 ], fb="Đếm những con số lặp lại là một cách tìm cấu trúc ẩn của bức tranh.", d=q("Q2D.4_B"),
    **cond("Người dùng muốn biết các nhóm ba người là ai", b("BRANCH_3D"))),
 "Q2D.4_B": Q("Mình đã phóng to ba ô cửa ở cuối phòng trên màn hình rồi đó. Bạn thấy ô cửa ở giữa khác hai ô bên cạnh thế nào?", [
   ("To hơn và sáng hơn", "Bạn thấy ô giữa rộng hơn hẳn, và ánh sáng ở đó dồn lại ngay sau mái tóc người ở giữa.", None),
   ("Có một đường cong phía trên", "Bạn để ý phía trên ô cửa giữa có một đường cong nhô ra, như một mái vòm nhỏ trên đầu người ở giữa.", None),
   ("Giống nhau, chỉ khác kích thước", "Bạn thấy ba ô cửa cùng một kiểu, chỉ ô giữa được vẽ lớn hơn để ôm lấy người ngồi trước nó.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn khung trên của ô giữa rồi so với hai ô bên nhé.", None),
 ], fb="Ô cửa phía sau có thể làm thay việc của một vầng sáng quanh nhân vật chính.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Bạn thử nhìn dọc mặt bàn: khăn trắng có sọc, bánh, đĩa, ly, và ở bên trái có một lọ muối bị đổ. Chi tiết nào khiến bạn dừng lại?", [
   ("Lọ muối bị đổ", "Bạn dừng ở lọ muối đổ ngay trước nhóm bên trái, chi tiết nhỏ mà rất khó bỏ qua khi đã thấy.", None),
   ("Khăn trải bàn có sọc", "Bạn để ý khăn trắng kẻ sọc xanh, nếp gấp còn rõ, được vẽ rất tỉ mỉ.", None),
   ("Những mẩu bánh", "Bạn để ý những mẩu bánh trải dọc bàn, gần tay nhiều người.", None),
   ("Mình chưa nhìn mặt bàn", "Không sao, mặt bàn hay bị bỏ qua vì mắt bị các gương mặt kéo đi; bạn thử nhìn dọc dải khăn trắng nhé.", None),
 ], fb="Đồ vật trên bàn là những nhân vật thầm lặng, nhiều khi chúng nói rất nhiều.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Mọi người đều ngồi cùng một phía bàn, không ai quay lưng về phía bạn. Bạn thấy cách sắp xếp ấy thế nào?", [
   ("Như một sân khấu", "Bạn thấy ai cũng hướng ra phía người xem, đúng như cách dựng một cảnh diễn.", None),
   ("Không giống bữa ăn thật", "Bạn thấy ngoài đời, mười ba người khó ngồi chung một phía bàn như vậy.", None),
   ("Giúp thấy rõ mọi gương mặt", "Bạn thấy không ai quay lưng, nên ta đọc được cảm xúc của từng người.", None),
 ], fb="Họa sĩ đôi khi hy sinh sự giống thật để người xem thấy rõ hơn.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi vì sao mọi người ngồi cùng một phía bàn", "C10")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại thật xa và chỉ nhìn các khối người dọc chiếc bàn nhé. Bạn thấy họ được sắp xếp thế nào?", [
   ("Thành từng nhóm nhỏ", "Bạn thấy những nhóm ba người tách rõ, như những hợp âm trong một bản nhạc.", None),
   ("Đối xứng hai bên người ở giữa", "Bạn thấy hai bên người ở giữa đều có hai nhóm, một sự cân bằng rất chặt.", None),
   ("Lên xuống như sóng", "Bạn thấy các đỉnh đầu nhô lên hạ xuống liên tục dọc chiếc bàn, như sóng.", None),
   ("Lộn xộn", "Bạn thấy thoạt nhìn có vẻ lộn xộn; nhìn lâu, có thể bạn sẽ thấy một trật tự ẩn bên dưới.", None),
 ], fb="Leonardo sắp xếp mười ba người sao cho vừa náo động vừa có trật tự.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về các nhóm ba người", "C4")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Đỏ và xanh của áo", "Bạn thấy đỏ và xanh xen kẽ trên áo các nhân vật, rõ nhất ở người ngồi giữa.", None),
   ("Nâu đất của căn phòng", "Bạn thấy tường, trần và thảm cùng mang tông nâu trầm làm nền.", None),
   ("Trắng của khăn bàn", "Bạn thấy dải khăn trắng chạy ngang như một đường sáng chia đôi bức tranh.", None),
   ("Mọi màu đều đã nhạt", "Bạn thấy màu đã phai nhiều, nhưng vẫn còn phân biệt được các mảng chính.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hết mọi người, chỉ để lại trần nhà và hai bức tường trên màn hình. Khi căn phòng trống, bạn có còn thấy mắt mình bị kéo vào giữa không?", [
   ("Vẫn bị kéo vào giữa", "Bạn thấy trần kẻ ô và hai hàng thảm tự chúng đã dồn mắt về bức tường cuối, dù không còn ai ngồi đó.", None),
   ("Căn phòng sâu hơn", "Bạn nhận ra khi không còn người, chiều sâu của căn phòng hiện ra rõ hơn, như một hành lang dài.", None),
   ("Trống và lạnh", "Bạn thấy căn phòng trống trải hẳn: thiếu con người, nó chỉ còn là một khung cứng và tối.", None),
   ("Mình không chắc", "Không sao, bạn thử dò theo mép trần từ hai bên vào giữa, xem chúng có gặp nhau không nhé.", None),
 ], fb="Che mọi người đi giúp mình thấy căn phòng đang âm thầm làm gì cho câu chuyện.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi ánh sáng chiếu vào trong căn phòng. Theo bạn, ánh sáng từ đâu tới?", [
   ("Từ bên trái", "Nhiều gương mặt được chiếu sáng từ phía trái, như có một cửa sổ ngoài khung tranh.", q("Q2E.3_A")),
   ("Từ các cửa sổ phía sau", "Bạn thấy các ô cửa cuối phòng đưa ánh sáng vào, nhất là quanh người ở giữa.", q("Q2E.3_B")),
   ("Từ cả hai phía", "Bạn để ý có thể có hai nguồn sáng: một phía trước bên trái và một sau lưng các nhân vật.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, thử nhìn bên nào của các gương mặt sáng hơn nhé.", q("Q2E.3_C")),
 ], fb="Tìm nguồn sáng là cách để hiểu họa sĩ muốn ta nhìn vào đâu.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng từ bên trái làm có người sáng rõ, có người chìm vào bóng. Bạn để ý ai đang ở trong bóng tối?", [
   ("Người cầm túi ở nhóm bên trái", "Bạn để ý người cầm túi ngả hẳn vào vùng tối, gương mặt khó nhìn nhất bàn.", None),
   ("Một vài người ở hai đầu bàn", "Bạn thấy hai đầu bàn cũng có những mảng tối, dù không đậm bằng.", None),
   ("Mình không thấy ai rõ", "Không sao, bạn thử nhìn ngay bên trái người ở giữa, người thứ tư tính từ giữa ra nhé.", None),
 ], fb="Trong tranh của Leonardo, bóng tối thường không ngẫu nhiên.", d=q("Q2E.4"),
    **trig("Người dùng hỏi ai ngồi trong bóng tối", "C5")),
 "Q2E.3_B": Q("Ô cửa sau lưng người ở giữa sáng nhất tranh. Ánh sáng ấy làm thay đổi gì ở vùng trung tâm?", [
   ("Tạo một khung sáng cho gương mặt", "Bạn thấy đầu người ở giữa hiện lên trên nền sáng như một hình cắt rõ nét.", None),
   ("Làm trung tâm yên tĩnh hơn", "Ánh sáng dịu và đều quanh người ở giữa khác hẳn những mảng sáng tối hai bên.", None),
   ("Không thay đổi gì nhiều", "Bạn thấy trung tâm nổi bật nhờ cách ngồi hơn là nhờ ánh sáng.", None),
 ], fb="Ánh sáng tự nhiên từ cửa sổ là một cách vẽ thiêng liêng mà không cần vàng hay hào quang.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn một gương mặt bất kỳ và so hai bên má: bên nào sáng hơn?", [
   ("Bên trái sáng hơn", "Bạn thấy bên trái sáng hơn, như có một ô cửa tưởng tượng ở phía người xem đứng.", None),
   ("Bên phải sáng hơn", "Bạn thấy bên phải sáng hơn ở gương mặt ấy; bạn thử so thêm vài gương mặt khác xem có giống nhau không nhé.", None),
   ("Gần như đều nhau", "Bạn thấy hai bên gần như đều nhau, vì màu đã phai nên sáng tối cũng nhạt đi.", None),
 ], fb="So hai bên một gương mặt là cách đơn giản để tìm nguồn sáng.", d=q("Q2E.4")),
 "Q2E.4": Q("Bức tranh ngày nay đã mờ và bong tróc nhiều chỗ. Bạn nghĩ điều đó làm thay đổi cảm nhận của mình thế nào?", [
   ("Làm tranh có vẻ cổ kính hơn", "Bạn thấy những vết thời gian khiến bức tranh như một chứng nhân đã đi qua rất nhiều năm.", None),
   ("Làm mất nhiều chi tiết", "Bạn tiếc vì nhiều gương mặt và đồ vật đã khó nhận ra.", None),
   ("Khiến mình muốn biết nó từng ra sao", "Bạn tò mò bức tranh từng ra sao, một câu hỏi rất tự nhiên mà mình có thể tìm hiểu ở phần sau.", None),
   ("Không ảnh hưởng nhiều", "Bạn thấy bố cục và cử chỉ vẫn đủ mạnh, dù màu đã phai.", None),
 ], fb="Một bức tranh hư hại vẫn có thể rất mạnh nếu bố cục của nó đủ vững.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi vì sao tranh bị mờ, hư hại", "C8")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Bạn đã nhìn người ở giữa và người ngả vào bóng tối. Hai người này gần nhau trên bàn nhưng khác nhau ở điểm nào nhất?",
   "Nếu người cầm túi ngồi riêng ở phía bên kia bàn, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Người ở giữa lặng yên, còn nhóm bên phải thì giơ tay hỏi dồn. Bạn thấy sự đối lập ấy làm ai nổi bật hơn?",
   "Nếu người ở giữa cũng giơ tay lên giải thích, bạn nghĩ bức tranh sẽ thay đổi thế nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Bạn đã nhìn cả hai phía của người ở giữa. Phía nào phản ứng mạnh hơn, phía nào khó đoán hơn?",
   "Nếu phải chọn một bàn tay kể rõ nhất câu chuyện của bức tranh, bạn chọn bàn tay ở nhóm nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Các đường của căn phòng đều chạy về phía người ở giữa. Bạn thấy căn phòng đang 'nói' gì về Người?",
   "Nếu căn phòng không có ô cửa sáng phía sau, bạn nghĩ người ở giữa có còn nổi bật như vậy không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Căn phòng cân đối và ánh sáng có chủ đích. Bạn thấy hai điều đó cùng tạo nên không khí gì?",
   "Nếu căn phòng được vẽ lộn xộn như các nhân vật, bạn nghĩ bức tranh có còn đứng vững không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Bạn đã nhìn ánh sáng và nhóm bên trái. Bóng tối quanh người cầm túi có làm bạn nhìn người ấy khác đi không?",
   "Nếu cả bàn đều sáng đều nhau, bạn nghĩ có dễ nhận ra ai là người đáng ngờ không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chính lan khắp chiếc bàn trong khoảnh khắc này là gì?", [
   ("Sửng sốt", "Bạn thấy sự sửng sốt ở khắp nơi: mắt mở to, tay bật ra, người chồm tới.", q("Q3A.2_A")),
   ("Nghi ngờ lẫn nhau", "Người hỏi nhau, người chỉ tay, người tự áp tay vào ngực: lòng tin đang lung lay.", q("Q3A.2_B")),
   ("Đau buồn", "Người trẻ nghiêng đầu và người ở giữa cúi mắt: nỗi buồn len giữa sự náo động.", q("Q3A.2_C")),
   ("Phẫn nộ", "Bạn thấy sự phẫn nộ trong những bàn tay nắm chặt và những dáng chồm tới.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy mỗi nhóm mang một cảm xúc khác, cả bàn như một bảng cảm xúc thu nhỏ.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những khoảnh khắc cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự sửng sốt thường đến khi điều không ngờ xảy ra. Theo bạn, điều gì khiến mọi người sửng sốt đến vậy?", [
   ("Một lời nói bất ngờ", "Bạn nghĩ tới một lời nói bất ngờ, đủ làm cả bàn chết lặng rồi bùng lên cùng lúc.", None),
   ("Một sự thật khó tin", "Bạn nghĩ tới một sự thật khó tin, khiến người ta không biết phải phản ứng thế nào.", None),
   ("Mình không chắc", "Không chắc cũng không sao, mình có thể tìm hiểu câu chuyện ở phần sau.", None),
 ], fb="Tìm nguyên nhân của một cảm xúc là cách hiểu khoảnh khắc trong tranh.", d=q("Q3A.3_A"),
    **trig("Người dùng hỏi điều gì vừa xảy ra", "C1")),
 "Q3A.3_A": Q("Bạn thử nhìn lại bức tranh với sự sửng sốt ấy trong đầu. Ai là người duy nhất không sửng sốt?", [
   ("Người ở giữa", "Bạn chọn người ở giữa, người duy nhất lặng yên, như đã biết trước tất cả.", None),
   ("Người cầm túi", "Bạn chọn người cầm túi, người có vẻ chột dạ hơn là sửng sốt.", None),
   ("Người trẻ nghiêng đầu", "Bạn chọn người trẻ nghiêng đầu, người có vẻ buồn hơn là bất ngờ.", None),
 ], fb="Tìm người khác biệt giữa đám đông là chìa khóa của nhiều bức tranh.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Nghi ngờ là một cảm xúc lan rất nhanh. Bạn thấy sự nghi ngờ trong tranh hướng về đâu?", [
   ("Về người khác", "Bạn thấy nghi ngờ hướng về người khác: những ngón tay chỉ, những cái nhìn dò xét.", None),
   ("Về chính mình", "Bạn thấy nghi ngờ hướng về chính mình, như người áp tay vào ngực đang tự hỏi.", None),
   ("Về người ở giữa", "Bạn thấy nghi ngờ hướng về người ở giữa, người vừa nói ra điều ấy.", None),
 ], fb="Sự nghi ngờ có thể hướng ra ngoài hoặc hướng vào trong, và bức tranh có cả hai.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Theo bạn, trong bức tranh có ai trông như đã biết rõ câu trả lời không?", [
   ("Người ở giữa", "Bạn thấy vẻ lặng yên của người ở giữa như của một người đã biết mọi điều.", None),
   ("Người cầm túi trong bóng tối", "Bạn thấy người cầm túi trong bóng tối có lẽ là người biết rõ nhất mà lại im lặng.", None),
   ("Không ai cả", "Bạn thấy cả bàn đều đang tìm câu trả lời, chưa ai biết chắc.", None),
 ], fb="Người biết câu trả lời trong một đám đông đang hỏi thường là người im lặng.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Có những nỗi buồn lặng lẽ, không thành tiếng. Bạn thấy nỗi buồn ấy rõ nhất ở ai?", [
   ("Người ở giữa", "Bạn thấy nỗi buồn ở người ở giữa, trong ánh mắt cúi xuống rất sâu.", None),
   ("Người trẻ bên trái", "Bạn thấy nỗi buồn ở người trẻ bên trái, hai tay đan chặt.", None),
   ("Cả hai, như phản chiếu nhau", "Bạn thấy hai người nghiêng đầu về hai phía như hai nửa của một nỗi buồn.", None),
 ], fb="Nỗi buồn lặng lẽ giữa sự xôn xao làm bức tranh có chiều sâu cảm xúc.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Đôi mắt khép hờ", "Bạn chọn đôi mắt khép hờ, dấu hiệu rõ nhất của một nỗi buồn không nói ra.", q("Q3A.4")),
   ("Hai bàn tay đan chặt", "Bạn chọn hai bàn tay đan chặt của người trẻ, như đang cố giữ mình lại.", q("Q3A.4")),
   ("Khoảng trống quanh người ở giữa", "Khoảng trống làm Người như một mình, mình cùng nghĩ thêm về không gian nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Sự phẫn nộ trong tranh hướng về ai, theo bạn?", [
   ("Về kẻ phản bội chưa biết là ai", "Bạn thấy cơn giận đang tìm chỗ để đổ vào, nhưng chưa biết đổ vào ai.", None),
   ("Về chính tình huống", "Bạn thấy cơn giận hướng về chính tình huống, về sự bất công của điều sắp xảy ra.", None),
   ("Mình không thấy phẫn nộ rõ", "Bạn thấy sửng sốt mạnh hơn giận dữ trên những gương mặt quanh bàn.", None),
 ], fb="Một cơn giận chưa biết hướng về đâu làm không khí càng căng thẳng.", d=q("Q3A.4"),
    **trig("Người dùng hỏi về người cầm dao", "C6")),
 "Q3A.2_E": Q("Mỗi nhóm một cảm xúc khác nhau. Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ bất ngờ tới chột dạ tới chất vấn", "Bạn thấy một hành trình cảm xúc chạy dọc chiếc bàn: từ bất ngờ, tới chột dạ, tới chất vấn.", None),
   ("Mạnh dần về phía giữa", "Bạn thấy càng gần giữa, cảm xúc càng dồn nén và mạnh hơn.", None),
   ("Mình chưa thấy quy luật", "Không thấy quy luật cũng không sao, có thể chính sự đa dạng là điều bức tranh muốn giữ.", None),
 ], fb="Đọc cảm xúc theo chiều ngang là đọc bức tranh như một câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người ở giữa", "Bạn muốn nhìn lại người ở giữa, mình cùng quay lại giữa bàn nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Mình ngồi ở đâu trước bàn ăn", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Bức tranh trong phòng ăn", "Mình cùng nghĩ về nơi bức tranh được vẽ nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một câu chuyện. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một giây sau một câu nói", "Bạn thấy bức tranh giữ lại một giây sau một câu nói, khi cả bàn như đông cứng.", None),
   ("Một bước ngoặt", "Bạn thấy bức tranh giữ lại một bước ngoặt, sau đó không gì còn như trước nữa.", None),
   ("Bản chất của con người", "Bạn thấy bức tranh giữ lại bản chất con người, mỗi người phản ứng một kiểu.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì những cử chỉ trong tranh đủ rõ để ai cũng đọc được.", None),
   ("Có lẽ khác", "Bạn nghĩ mười ba gương mặt sẽ cho mười ba lối vào khác nhau.", None),
   ("Mỗi người sẽ thấy mình ở một nhân vật", "Bạn nghĩ mỗi người sẽ tìm thấy mình trong một phản ứng nào đó quanh bàn.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Mình thử nghĩ về chính bạn, người đang đứng trước chiếc bàn dài. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Một vị khách ngồi đối diện", "Bạn thấy mình như vị khách ngồi đối diện, vì mọi người ngồi một phía như chừa chỗ cho người xem.", q("Q3B.2_A")),
   ("Một người chứng kiến từ xa", "Bạn thấy mình là người chứng kiến từ xa, đứng ở cuối phòng nhìn cả cảnh diễn ra.", q("Q3B.2_B")),
   ("Một người bị cuốn vào", "Bạn thấy mình bị cuốn vào, những cử chỉ mạnh mẽ khiến mình cũng muốn lên tiếng.", q("Q3B.2_C")),
   ("Không cảm thấy mối quan hệ cụ thể", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là vị khách ngồi đối diện, bạn sẽ hỏi người ở giữa câu gì?", [
   ("Người ấy là ai?", "Bạn hỏi đúng câu mà cả bàn đang hỏi, như đã bước hẳn vào câu chuyện.", None),
   ("Vì sao Người vẫn bình thản?", "Bạn hỏi vì sao người ấy vẫn bình thản, một câu chạm tới điều bí ẩn nhất của gương mặt ở giữa.", None),
   ("Mình sẽ im lặng", "Bạn chọn im lặng, một cách tôn trọng khoảnh khắc nặng nề ấy.", None),
 ], fb="Đặt mình vào bàn ăn là cách biến người xem thành người trong cuộc.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Đứng từ xa, bạn thấy cả bàn như một khối. Nhìn từ xa giúp bạn thấy điều gì mà nhìn gần không thấy?", [
   ("Các nhóm ba người", "Bạn thấy từ xa mới rõ nhịp các nhóm ba người, như những khối nhạc.", None),
   ("Căn phòng dẫn vào giữa", "Bạn thấy từ xa mới rõ mọi đường thẳng dồn về người ở giữa.", None),
   ("Làn sóng cảm xúc", "Bạn thấy từ xa mới rõ cảm xúc lan dọc bàn như một làn sóng.", None),
 ], fb="Khoảng cách nhìn cũng là một lựa chọn, và mỗi khoảng cách cho một bức tranh khác.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Cảm giác bị cuốn vào thường đến từ đâu, theo bạn?", [
   ("Từ những bàn tay hướng ra ngoài", "Bạn thấy những bàn tay chìa về phía trước như mời người xem cùng tham gia.", None),
   ("Từ căn phòng như nối dài", "Bạn thấy căn phòng như nối tiếp không gian nơi mình đứng.", None),
   ("Từ câu chuyện quen thuộc", "Bạn thấy câu chuyện quen thuộc khiến người xem dễ thấy mình trong đó.", None),
 ], fb="Một bức tranh lôi cuốn được người xem là bức tranh đã thành công trong việc kể chuyện.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người ở giữa ngẩng lên nhìn thẳng vào bạn. Bạn nghĩ Người sẽ nói gì?", [
   ("Một lời trấn an", "Bạn nghe một lời trấn an từ ánh nhìn bình thản, như muốn nói “đừng sợ”.", None),
   ("Một câu hỏi", "Bạn nghe một câu hỏi ngược lại người xem: “còn bạn thì sao?”.", None),
   ("Không nói gì cả", "Bạn thấy một cái nhìn im lặng đôi khi nói nhiều hơn mọi lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng mười ba người trong tranh cùng quay lại nhìn bạn. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mình thành nhân vật chính", "Bạn thấy mình bỗng thành tâm điểm của câu chuyện khi cả bàn nhìn về phía mình.", None),
   ("Mất đi sự sống động", "Bạn thấy phản ứng của họ với nhau mới là điều làm bức tranh sống, quay ra thì mất đi điều ấy.", None),
   ("Đáng sợ hơn", "Bạn thấy mười ba ánh mắt cùng nhìn sẽ là một cảm giác rất nặng.", None),
   ("Không thay đổi nhiều", "Bạn thấy câu chuyện vẫn nằm ở người ở giữa, dù mọi người nhìn đi đâu.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh được vẽ trên bức tường cuối phòng ăn của một tu viện, nơi các tu sĩ ngồi dùng bữa mỗi ngày. Bạn nghĩ điều đó có ý nghĩa gì?", [
   ("Hai bữa ăn gặp nhau", "Bạn thấy hai bữa ăn gặp nhau: các tu sĩ ăn trước một bữa ăn được vẽ.", q("Q3C.2_A")),
   ("Một lời nhắc mỗi ngày", "Bạn thấy một lời nhắc mỗi ngày, câu chuyện hiện diện trước mặt ở mỗi bữa ăn.", q("Q3C.2_B")),
   ("Căn phòng như kéo dài vào tường", "Bạn thấy căn phòng vẽ như kéo dài căn phòng thật vào trong bức tường.", q("Q3C.2_C")),
 ], fb="Nơi một bức tranh được treo có thể thay đổi cả ý nghĩa của nó.",
    **trig("Người dùng hỏi bức tranh ở đâu, vẽ cho ai", "C2")),
 "Q3C.2_A": Q("Nhớ lại một bữa ăn đông người khi có ai đó báo một tin bất ngờ, không khí lúc ấy có giống trong tranh không?", [
   ("Có, cũng xôn xao như vậy", "Bạn nhận ra không khí ấy: một tin bất ngờ giữa bữa ăn quả thật làm cả bàn nhao lên như thế.", None),
   ("Có, nhưng không căng như vậy", "Bạn thấy ngoài đời ít khi có tin nặng như vậy, nhưng cảm giác thì quen.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu ngày nào bạn cũng ăn trước bức tranh này, bạn nghĩ mình sẽ để ý điều gì sau nhiều năm?", [
   ("Mỗi ngày một gương mặt mới", "Bạn nghĩ mỗi ngày sẽ thấy một gương mặt mới, mười ba gương mặt đủ cho rất nhiều ngày.", None),
   ("Tranh dần phai đi", "Bạn nghĩ mình sẽ thấy tranh dần phai đi, từng chút một qua năm tháng.", None),
   ("Sự bình thản ở giữa", "Bạn nghĩ sau nhiều năm, điều đọng lại là gương mặt lặng yên ở giữa.", None),
 ], fb="Sống lâu cùng một bức tranh là cách nhìn nó sâu nhất.", d=q("Q3C.3"),
    **trig("Người dùng hỏi về sự hư hại theo thời gian", "C8")),
 "Q3C.2_C": Q("Nếu căn phòng vẽ nối tiếp căn phòng thật, bạn nghĩ người ngồi ăn trong phòng sẽ cảm thấy thế nào?", [
   ("Như đang ngồi cùng bàn", "Bạn thấy ranh giới giữa tranh và đời thật như mờ đi, như đang ngồi cùng bàn.", None),
   ("Như được chứng kiến lịch sử", "Bạn thấy câu chuyện xưa như diễn ra ngay trong căn phòng mình đang ngồi.", None),
   ("Không khác mấy", "Bạn thấy tranh vẫn là tranh, dù vẽ khéo đến đâu.", None),
 ], fb="Một bức tranh tường có thể biến căn phòng thành một phần của câu chuyện.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ về thời gian ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh cùng căn phòng và thời gian quanh nó. Khi nghĩ về mối liên hệ ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên ý nghĩa hơn", "Bạn thấy khi các phần nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình quý bức tranh hơn", "Bạn quý bức tranh hơn khi biết nó đã qua bao nhiêu thử thách.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại căn phòng", "Bạn muốn nhìn lại căn phòng, mình cùng quay lại trần nhà và các ô cửa nhé.", b("BRANCH_2D")),
 ], fb="Nhìn một bức tranh cùng nơi chốn của nó thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Bức tranh vẽ khoảnh khắc nào?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Các môn đồ là ai, ngồi ở đâu?", "", q("Q3D.2_B"), {"context": ["C4", "C5", "C6"]}),
   ("Ai đặt vẽ, vẽ ở đâu?", "", q("Q3D.2_C"), {"context": ["C2", "C10"]}),
   ("Vì sao tranh bị hư hại nhiều?", "", q("Q3D.2_D"), {"context": ["C3", "C8"]}),
   ("Leonardo đã dẫn mắt người xem thế nào?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Có giai thoại nào thú vị không?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Ban đầu bức tranh trông ra sao?", "", q("Q3D.2_G"), {"context": ["C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Biết đây là khoảnh khắc ngay sau lời báo trước về sự phản bội, bạn nhìn lại các gương mặt có thấy khác không?", [
   ("Mọi phản ứng rõ nghĩa hơn", "Bạn thấy biết câu chuyện rồi, mỗi cử chỉ bỗng có một câu trả lời riêng.", S4),
   ("Mình muốn tìm lại kẻ phản bội", "Bạn muốn tìm lại kẻ phản bội, mình cùng quay lại nhóm bên trái nhé.", b("BRANCH_2B")),
   ("Cảm nhận vẫn như trước", "Bạn thấy những gì mình thấy bằng mắt đã đủ để cảm nhận khoảnh khắc ấy.", S4),
 ], fb="Biết câu chuyện giúp đọc tranh, nhưng cái nhìn của bạn vẫn là điểm khởi đầu."),
 "Q3D.2_B": Q("Biết tên từng người rồi, bạn có muốn nhìn lại một nhóm nào đó không?", [
   ("Nhóm bên trái gần giữa", "Mình cùng quay lại Giuđa, Phêrô và Gioan nhé.", b("BRANCH_2B")),
   ("Các nhóm bên phải", "Mình cùng quay lại Tôma, Giacôbê, Philípphê và nhóm cuối bàn nhé.", b("BRANCH_2C")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Tên gọi giúp mình nhớ, còn cử chỉ giúp mình hiểu."),
 "Q3D.2_C": Q("Một bức tranh khổng lồ trên tường phòng ăn tu viện, do một công tước đặt vẽ. Điều đó khiến bạn nghĩ gì?", [
   ("Nó gắn với đời sống hằng ngày", "Bạn thấy đây không phải tranh để treo bảo tàng, mà để sống cùng mỗi ngày.", S4),
   ("Người đặt vẽ rất quyền lực", "Bạn thấy chỉ người có quyền lực lớn mới đặt được một công trình như vậy.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết bức tranh được vẽ cho ai giúp mình hình dung nó từng sống ở đâu."),
 "Q3D.2_D": Q("Leonardo chọn một cách vẽ để được làm chậm và sửa nhiều, nhưng chính cách ấy làm tranh hỏng sớm. Bạn nghĩ sao về lựa chọn này?", [
   ("Đáng tiếc", "Bạn tiếc vì một bức tranh lớn như vậy đã mất đi phần lớn màu gốc.", S4),
   ("Đáng giá", "Bạn thấy đáng giá, vì có lẽ nhờ được làm chậm, những gương mặt mới sâu sắc như vậy.", S4),
   ("Mình muốn nhìn lại các vết thời gian", "Bạn muốn nhìn lại các vết thời gian, mình cùng nhìn lại màu và ánh sáng nhé.", b("BRANCH_2E")),
 ], fb="Mỗi lựa chọn của họa sĩ đều có cái giá của nó."),
 "Q3D.2_E": Q("Đọc về điểm tụ phối cảnh xong, bạn có muốn tự mình kiểm tra trên tranh không?", [
   ("Có", "Mình cùng quay lại căn phòng và các đường thẳng nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Thấy tận mắt một điều vừa đọc làm mình nhớ nó lâu hơn."),
 "Q3D.2_F": Q("Giai thoại thì chưa chắc đúng, nhưng vẫn được kể lại suốt năm thế kỷ. Theo bạn, vì sao người ta thích kể những chuyện như vậy?", [
   ("Vì nó làm họa sĩ gần gũi hơn", "Bạn thấy một giai thoại dí dỏm làm người vẽ gần gũi hơn, cũng là một con người có cá tính.", None),
   ("Vì nó làm bức tranh thêm bí ẩn", "Bạn thấy chuyện kể quanh một bức tranh làm nó thêm sức hút.", None),
   ("Mình thích sự thật hơn", "Bạn thích sự thật hơn, một thái độ tỉnh táo: giai thoại cần được tách khỏi tư liệu.", None),
 ], fb="Phân biệt giai thoại và tư liệu là một kỹ năng quan trọng khi đọc về nghệ thuật.", d=S4),
 "Q3D.2_G": Q("Nhờ các bản sao, người ta biết được nhiều chi tiết đã mất. Bạn có muốn được nhìn bức tranh như lúc vừa vẽ xong không?", [
   ("Rất muốn", "Bạn tò mò về những màu sắc đầu tiên khi bức tranh vừa vẽ xong.", S4),
   ("Mình thích nó như bây giờ", "Bạn thích bức tranh như bây giờ, vì những vết thời gian cũng là một phần câu chuyện của nó.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Một bức tranh hôm nay là kết quả của cả người vẽ lẫn thời gian."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người trong bóng tối", "Bạn nhìn từ người trong bóng tối: cả bàn sáng rực, còn mình thì đang giấu một điều.", None),
   ("Qua mắt người trẻ nghiêng đầu", "Bạn nhìn từ người trẻ nghiêng đầu: bức tranh là một nỗi buồn rất riêng.", None),
   ("Qua mắt người ngồi cuối bàn", "Bạn nhìn từ người ngồi cuối bàn: mọi chuyện đang diễn ra xa và chưa rõ ràng.", None),
   ("Qua mắt người ở giữa", "Bạn nhìn từ người ở giữa: mười hai người là mười hai câu hỏi đổ dồn về mình.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc của mình, một nguồn hiểu tranh rất thật.", None),
   ("Câu chuyện mình đã biết từ trước", "Bạn dựa vào câu chuyện đã biết từ trước; nó giúp đọc tranh, nhưng cũng có thể che bớt điều mắt thấy.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, câu chuyện đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã dừng lại ở người ở giữa, trục yên lặng của cả chiếc bàn.",
  "Bạn đã nhìn nhóm bên trái, nơi có chiếc túi nhỏ, người trẻ nghiêng đầu và người ngả vào bóng.",
  "Bạn đã nhớ những bàn tay bên phải, cả một cuốn từ điển cử chỉ dọc mép bàn.",
  "Bạn đã nhìn căn phòng, nơi mọi đường thẳng âm thầm dẫn mắt vào giữa.",
  "Bạn nhớ cách mười ba người được sắp xếp thành từng nhóm, như con mắt của người vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
