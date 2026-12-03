"""Kịch bản Socratic cho Léal Souvenir (Jan van Eyck, 1432), viết theo luồng Mona_Lisa / Landscape_with_St_Jerome.
Chạy: python build_leal.py <MuseumApp root>  -> content/paintings/leal-souvenir/script.json"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("ms", ROOT / "tools" / "make_script.py")
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)

S4 = {"type": "stage", "id": "STAGE_4"}


def q(i): return {"type": "question", "id": i}
def b(i): return {"type": "branch", "id": i}


def Q(text, opts=(), fb="", d=None, itype=None, **kw):
    """opts: (label, feedback[, next[, extra]])"""
    out = {"text": text, "input_type": itype or ("choice_with_free_input" if opts else "free_text")}
    if opts:
        os_ = []
        for k, o in enumerate(opts):
            od = {"id": "ABCDEFGHIJ"[k], "label": o[0]}
            if len(o) > 2 and o[2]:
                od["next"] = o[2]
            if o[1]:
                od["feedback"] = o[1]
            if len(o) > 3 and o[3]:
                od.update(o[3])
            os_.append(od)
        out["options"] = os_
        if len(os_) > 5:
            out["max_options_exception"] = True
    if fb:
        out["feedback"] = fb
    if d:
        out["default_next"] = d
    out.update(kw)
    return out


def trig(cond, *codes):
    return {"context_trigger": {"condition": cond, "context": list(codes)}}


CL = {"entry_hint": "color_light"}

# =============================================================================== STAGE 1
s1 = {
 "Q1": Q("Hãy dành vài giây nhìn toàn bộ bức tranh, từ gương mặt xuống tới bờ tường đá phía dưới, chưa cần tìm chi tiết nào cả. "
         "Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
    ("Nghiêm nghị, trầm lặng", "Bạn cảm thấy sự trầm lặng: ông đứng yên trên nền tối, môi khép lại, không một cử động thừa.", q("Q1.1_A")),
    ("Bí ẩn, khó đoán", "Bạn cảm thấy sự khó đoán: ông không nhìn về phía mình, và phía dưới có những dòng chữ chưa rõ nghĩa.", q("Q1.1_B")),
    ("Chân thật, gần gũi", "Gương mặt này không được làm đẹp đi, nên ông trông như một người mình có thể gặp ngoài phố.", q("Q1.1_C")),
    ("Buồn, xa xăm", "Cảm giác xa xăm ấy có thể đến từ ánh mắt nhìn đi nơi khác và khoảng tối bao quanh ông.", q("Q1.1_D")),
    ("Trang trọng", "Chiếc khăn xanh, chiếc áo đỏ và dòng chữ lớn khắc trên đá đều góp vào vẻ trang trọng ấy.", q("Q1.1_E")),
    ("Tò mò, như có một lời nhắn", "Bạn cảm thấy một lời nhắn: có chữ khắc trên đá, có cả nét chữ trên cuộn giấy trong tay ông.", q("Q1.1_F")),
    ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm rồi xem điều gì hiện ra.", q("Q1.1_G")),
    ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Vẻ trầm lặng thường hiện ra từ những chi tiết rất nhỏ. Bạn thử nhìn lại một lượt nhé: điều gì khiến bạn thấy ông nghiêm nghị, trầm lặng?", [
    ("Đôi môi mím lại", "Bạn để ý đôi môi: khép chặt, không cong lên cũng không trễ xuống, giữ cả gương mặt trong im lặng.", b("BRANCH_2A")),
    ("Ánh mắt nhìn sang bên", "Bạn để ý ánh mắt: không hướng về mình mà trôi sang một bên, như ông đang chìm trong suy nghĩ riêng.", b("BRANCH_2A")),
    ("Chiếc khăn ôm quanh đầu", "Bạn để ý chiếc khăn: quấn gọn quanh đầu, che hết mái tóc, như một khung tối ôm lấy gương mặt.", b("BRANCH_2B")),
    ("Nền tối phía sau", "Bạn để ý nền tối: gần như đen, không căn phòng, không cảnh vật, làm mọi thứ quanh ông lặng đi.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem vẻ trầm lặng ấy nằm ở đâu trên tranh nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Cảm giác khó đoán ấy rất đáng để mình cùng nhìn kỹ hơn. Theo bạn, điều gì trong bức tranh tạo ra cảm giác đó?", [
    ("Ánh mắt không nhìn mình", "Một người ở rất gần mà lại nhìn đi nơi khác thường khiến mình tò mò ông đang nghĩ gì.", b("BRANCH_2A")),
    ("Cuộn giấy có chữ trong tay", "Bạn để ý cuộn giấy: một vật nhỏ màu kem trong tay ông, mặt ngoài có vài nét chữ không đọc được.", b("BRANCH_2C")),
    ("Những dòng chữ trên bờ tường", "Ba dòng chữ trên đá, có dòng viết bằng chữ cái lạ, rất dễ khiến người xem thắc mắc.", b("BRANCH_2D")),
    ("Không thể chỉ ra một chi tiết cụ thể", "Có khi cảm giác bí ẩn đến từ cả bức tranh, mình cùng lùi lại nhìn tổng thể nhé.", b("BRANCH_2E")),
 ], fb="Cảm giác khó đoán thường có một chỗ bắt đầu, mình cùng đi tìm nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Có những bức chân dung khiến mình thấy như đang gặp một người quen ngoài phố. Bạn cảm thấy sự chân thật ấy rõ nhất ở đâu?", [
    ("Những nét mặt rất bình thường", "Gò má, nếp nhăn, sống mũi đều được giữ nguyên như ngoài đời, không tô vẽ thêm.", b("BRANCH_2A")),
    ("Đôi mắt", "Bạn để ý đôi mắt: lòng mắt có một điểm sáng nhỏ và ánh ướt, như mắt của một người đang sống.", b("BRANCH_2A")),
    ("Bàn tay cầm cuộn giấy", "Bạn để ý bàn tay: những ngón tay đang cầm một cuộn giấy nhỏ, một cử chỉ rất đời thường.", b("BRANCH_2C")),
    ("Chiếc khăn và chiếc áo", "Lớp len, lớp lông, nếp vải đều trông như sờ được, nên cả con người cũng thật hơn.", b("BRANCH_2B")),
 ], fb="Mình cùng nhìn gần vào chỗ khiến bạn thấy ông thật nhất nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Đôi khi một bức tranh khiến mình chùng lòng mà chưa rõ vì sao. Bạn thử lần theo cảm giác ấy nhé: nó đến từ đâu?", [
    ("Ánh mắt nhìn xa", "Bạn lần tới ánh mắt: nhìn về một nơi ngoài khung tranh, không dừng ở ai, gợi cảm giác xa xăm.", b("BRANCH_2A")),
    ("Vết nứt và chỗ sứt trên đá", "Bạn lần tới bờ tường: vết nứt chạy chéo qua đá và những chỗ mép bị sứt mang một vẻ cũ kỹ, mòn mỏi.", b("BRANCH_2D")),
    ("Nền tối bao quanh", "Bạn lần tới nền tối: khoảng đen trống trải quanh ông khiến ông như đứng một mình.", b("BRANCH_2E"), CL),
    ("Tổng thể bức tranh", "Có khi nỗi buồn nằm ở cách mọi thứ được sắp đặt, mình cùng lùi lại nhìn nhé.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác trang trọng có thể đến từ nhiều thứ trong một bức chân dung. Với bạn, điều gì đã tạo nên cảm giác đó?", [
    ("Chiếc khăn và trang phục", "Chiếc khăn len xanh và chiếc áo đỏ viền lông đều là những thứ được chọn kỹ.", b("BRANCH_2B")),
    ("Dòng chữ lớn trên đá", "Bạn để ý dòng chữ lớn: những con chữ như khắc sâu vào đá, gợi cảm giác của một tấm bia.", b("BRANCH_2D")),
    ("Gương mặt nghiêm", "Bạn để ý gương mặt: không cười, môi khép, mắt nhìn đi, một vẻ nghiêm làm cả bức tranh trang trọng.", b("BRANCH_2A")),
    ("Cách sắp xếp chặt chẽ", "Người đàn ông chiếm gần hết khung, bờ tường cắt ngang phía dưới, mọi thứ đều ngay ngắn.", b("BRANCH_2E")),
 ], fb="Mình cùng xem vẻ trang trọng ấy được tạo ra thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác 'có điều gì muốn nói' thường đến khi mắt mình bắt được một manh mối. Manh mối ấy nằm ở đâu?", [
    ("Dòng chữ trên bờ tường", "Bạn tìm thấy dòng chữ lớn: nằm ngay phía dưới, trước mặt người xem, là dòng chữ to nhất tranh.", b("BRANCH_2D")),
    ("Cuộn giấy trong tay", "Bạn tìm thấy cuộn giấy: nằm trong tay ông, mặt ngoài có chữ, như đang chờ ai đó mở ra đọc.", b("BRANCH_2C")),
    ("Ánh mắt nhìn sang bên", "Bạn tìm thấy ánh mắt: hướng đi nơi khác như đang nghĩ về một người hay một điều gì đó.", b("BRANCH_2A")),
    ("Màu sắc và ánh sáng", "Ánh sáng rơi đúng lên những chỗ họa sĩ muốn mình nhìn, đó cũng là một cách 'nói'.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo manh mối ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
    ("Gương mặt", "Bạn chọn gương mặt: mình cùng nhìn gần đôi mắt, đôi môi và những nét da của ông nhé.", b("BRANCH_2A")),
    ("Chiếc khăn và trang phục", "Bạn chọn trang phục: mình cùng nhìn gần chiếc khăn xanh lục, chiếc áo đỏ và viền lông ở cổ nhé.", b("BRANCH_2B")),
    ("Bàn tay và cuộn giấy", "Bạn chọn bàn tay: mình cùng nhìn gần những ngón tay và cuộn giấy nhỏ ở góc dưới bên trái nhé.", b("BRANCH_2C")),
    ("Phần đá phía dưới tranh", "Bạn chọn phần đá: mình cùng nhìn gần bờ tường, ba dòng chữ và những vết nứt trên đó nhé.", b("BRANCH_2D")),
    ("Bố cục và ánh sáng", "Bạn chọn lùi lại: mình cùng nhìn cách người đàn ông, bờ tường và nền tối được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}
REF = ms.refs()
h = ms.skeleton(REF, "stage1_free_input")          # khung chung, không mượn kịch bản tranh khác
h["routing_rules"][-1]["next"] = q("Q1.1_G")
s1["Q1.1_H"] = h

# =============================================================================== STAGE 2
b2a = {
 "Q2A.1": Q("Mình cùng nhìn gần vào gương mặt ông ấy nhé. Trên gương mặt này, điều gì giữ mắt bạn lại đầu tiên?", [
    ("Đôi mắt", "Bạn chọn đôi mắt: chỗ được vẽ kỹ nhất, có cả điểm sáng nhỏ và ánh ướt trong lòng mắt.", q("Q2A.2_A")),
    ("Hướng ánh mắt nhìn", "Bạn chọn hướng nhìn: ông không nhìn về phía mình, ánh mắt trôi sang một bên khung tranh.", q("Q2A.2_B")),
    ("Đôi môi mím lại", "Bạn chọn đôi môi: khép chặt thành một đường mảnh, chi tiết nhỏ mà nói nhiều về vẻ mặt.", q("Q2A.2_C")),
    ("Những nét mặt rất bình thường", "Gương mặt này không đẹp theo kiểu tranh vẽ, và chính điều đó khiến nó đáng nhìn.", q("Q2A.2_D")),
 ], fb="Gương mặt là nơi người xem thường dừng lại lâu nhất trước một bức chân dung."),
 "Q2A.2_A": Q("Mình đã phóng to đôi mắt trên màn hình rồi đó. Bạn thử nhìn thật gần vào chỗ ánh sáng chạm vào lòng mắt. Đôi mắt ấy cho bạn cảm giác thế nào?", [
    ("Tỉnh táo", "Bạn thấy sự tỉnh táo: điểm sáng nhỏ trong lòng mắt làm đôi mắt như đang chú ý vào điều gì.", None),
    ("Mệt mỏi", "Bạn thấy sự mệt mỏi: mí mắt hơi trĩu và vùng da quanh mắt sẫm lại, như sau nhiều đêm thức.", None),
    ("Đang nghĩ ngợi", "Bạn thấy ông đang nghĩ ngợi: đôi mắt không dừng ở vật gì cụ thể, như đang nhìn vào bên trong.", None),
    ("Ươn ướt, như sắp khóc", "Bạn thấy ánh ướt: lòng mắt long lanh như có nước, cảm giác sắp khóc có chỗ dựa ngay trên tranh.", None),
    ("Khó nói", "Khó gọi tên cũng là một cảm nhận: bạn thử nhìn thêm vào điểm sáng nhỏ trong lòng mắt nhé.", None),
 ], fb="Đôi mắt giữ lại rất nhiều cảm xúc, mỗi người lại đọc ra một kiểu.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Cảm giác ấy hẳn được gợi ra từ một điểm cụ thể. Theo bạn, nó đến từ đâu?", [
    ("Ánh sáng trong lòng mắt", "Bạn chọn điểm sáng trong lòng mắt: một chấm nhỏ thôi mà làm đôi mắt như đang sống.", None),
    ("Mí mắt và nếp nhăn quanh mắt", "Bạn chọn mí mắt và nếp nhăn: những nếp da quanh mắt vẽ kỹ như của một người thật đứng trước mình.", None),
    ("Lông mày gần như không thấy", "Lông mày rất mờ khiến vùng mắt trông trống trải, khác hẳn nhiều gương mặt khác.", None),
    ("Cả gương mặt cộng lại", "Bạn thấy cảm xúc nằm ở cả gương mặt: mắt, môi, gò má cộng lại, không riêng một chỗ nào.", None),
 ], fb="Tìm ra chỗ cảm xúc bắt đầu là bước khó nhất khi nhìn một gương mặt.", d=q("Q2A.4_A"),
    **trig("Người dùng nhắc tới độ tỉ mỉ, chi tiết của gương mặt, đôi mắt", "C8")),
 "Q2A.4_A": Q("Mình thử một thí nghiệm nhỏ nhé: lấy tay che phần dưới gương mặt, chỉ để lại đôi mắt. Chỉ nhìn đôi mắt thôi, cảm giác ban đầu của bạn có còn nguyên không?", [
    ("Vẫn như cũ", "Bạn thấy cảm giác vẫn như cũ: vậy là chỉ riêng đôi mắt đã giữ phần lớn cảm xúc của gương mặt.", q("Q2A.5_A")),
    ("Khác đi", "Bạn thấy cảm giác khác đi: phần bị che, đôi môi và gò má, cũng đang góp tiếng nói vào cảm xúc ấy.", q("Q2A.6_A")),
    ("Không chắc", "Không chắc cũng không sao: bạn thử che rồi bỏ che vài lần, so từng phần một nhé.", q("Q2A.6_A")),
 ], fb="Che bớt một phần là cách để biết mỗi phần của gương mặt đang nói gì."),
 "Q2A.5_A": Q("Nếu chỉ đôi mắt đã đủ nói lên cảm xúc ấy, bạn thử đặt cho ánh mắt này một từ nhé. Từ nào hợp nhất?", [
    ("Trầm tư", "Bạn chọn \"trầm tư\": hợp với một ánh mắt không dừng ở đâu, như đang lắng vào suy nghĩ.", None),
    ("Lặng lẽ", "Bạn chọn \"lặng lẽ\": một đôi mắt không lên tiếng, không đòi người xem chú ý.", None),
    ("Xa xăm", "Bạn chọn \"xa xăm\": hợp với hướng nhìn đi ra ngoài khung tranh, tới một nơi mình không thấy.", None),
    ("Điềm tĩnh", "Bạn chọn \"điềm tĩnh\": đôi mắt mở vừa phải, không nhíu lại, không mở to vì ngạc nhiên.", None),
 ], fb="Đặt tên cho một ánh mắt là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2A.6_A": Q("Vậy phần còn lại của gương mặt cũng góp tiếng nói. Theo bạn, phần nào đã làm cảm giác thay đổi?", [
    ("Đôi môi mím", "Bạn thấy đôi môi góp tiếng: môi khép chặt làm ánh mắt vốn xa xăm trông nghiêm hơn.", None),
    ("Gò má và nếp nhăn", "Bạn thấy gò má và nếp nhăn góp tiếng: chúng kể về tuổi tác và những năm tháng đã qua.", None),
    ("Chiếc khăn ôm quanh mặt", "Bạn thấy chiếc khăn góp tiếng: khung tối bao quanh làm gương mặt sáng nổi lên rõ hơn.", None),
    ("Mình chưa rõ", "Chưa rõ cũng không sao: cảm nhận đôi khi đến từ cả tổng thể, không riêng một chi tiết nào.", None),
 ], fb="Mỗi phần của gương mặt góp một chút vào cảm xúc chung.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử lần theo hướng mắt ông, chếch sang phía bên trái bức tranh. Bạn nghĩ ông đang nhìn về đâu?", [
    ("Một người đứng cạnh", "Bạn nghĩ ông đang nhìn một người đứng cạnh: ánh mắt như dừng ở ai đó ngay ngoài mép khung tranh.", None),
    ("Một điểm xa ngoài khung tranh", "Bạn nghĩ ông nhìn một điểm xa: ánh mắt kéo không gian rộng thêm về phía bên trái, ra ngoài khung.", None),
    ("Không nhìn gì, đang nghĩ", "Bạn nghĩ ông không nhìn gì: ánh mắt không dừng ở vật nào, như của một người đang nghĩ.", None),
    ("Khó đoán", "Bạn thấy khó đoán: không biết ông nhìn gì cũng chính là một phần của vẻ bí ẩn trên gương mặt.", None),
 ], fb="Hướng nhìn của nhân vật thường dẫn mắt người xem đi theo.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ông không nhìn thẳng vào bạn. Điều đó khiến bạn thấy mình ở vị trí nào khi đứng trước bức tranh?", [
    ("Một người quan sát lặng lẽ", "Bạn thấy mình là người quan sát lặng lẽ: không bị nhìn lại, mình có thể nhìn ông lâu hơn, kỹ hơn.", None),
    ("Một người bị phớt lờ", "Bạn thấy mình bị phớt lờ: một ánh mắt quay đi cũng đủ khiến người đứng trước tranh thấy hụt hẫng.", None),
    ("Một người mới gặp ông lần đầu", "Bạn thấy như lần gặp đầu: còn giữ khoảng cách, chưa nhìn thẳng vào nhau, như ánh mắt này.", None),
    ("Không cảm thấy gì đặc biệt", "Có người thấy thoải mái khi nhân vật không nhìn mình, như một tấm ảnh chụp lén.", None),
 ], fb="Ánh mắt của nhân vật quyết định khá nhiều vị trí của người xem.", d=q("Q2A.4_B")),
 "Q2A.4_B": Q("Mình thử tưởng tượng ông quay lại nhìn thẳng vào bạn. Bức tranh khi ấy sẽ khác đi thế nào?", [
    ("Gần gũi hơn", "Bạn thấy sẽ gần gũi hơn: một ánh mắt nhìn thẳng sẽ kéo người xem lại sát bờ tường.", None),
    ("Căng thẳng hơn", "Bạn thấy sẽ căng thẳng hơn: bị một gương mặt nghiêm nhìn thẳng có khi khiến mình muốn lùi lại.", None),
    ("Mất đi vẻ bí ẩn", "Bạn thấy vẻ bí ẩn sẽ mất: khi biết ông nhìn ai, phần khó đoán của gương mặt sẽ mỏng đi.", None),
    ("Không khác mấy", "Với bạn, vẻ mặt quan trọng hơn hướng nhìn: đôi môi và nếp da vẫn kể như cũ.", None),
 ], fb="Tưởng tượng một thay đổi nhỏ là cách để thấy chi tiết ấy quan trọng thế nào.", d=b("BRANCH_3B")),
 "Q2A.2_C": Q("Bạn thử nhìn kỹ đôi môi khép chặt nhé. Đôi môi ấy gợi cho bạn điều gì?", [
    ("Đang kìm nén điều gì", "Bạn thấy sự kìm nén: đôi môi mím lại như của người đang giữ một lời chưa nói ra.", None),
    ("Quyết tâm", "Bạn thấy sự quyết tâm: môi khép chặt thành một đường thẳng, như dấu hiệu của sự cương quyết.", None),
    ("Bình thản", "Bạn thấy sự bình thản: đôi môi không cong lên cũng không trễ xuống, nằm yên như mặt nước.", None),
    ("Hơi buồn", "Bạn thấy một nỗi buồn nhẹ: khóe môi không cười, hơi trĩu, gợi một điều gì đó không vui.", None),
    ("Khó nói", "Khó nói cũng là một cảm nhận: bạn thử nhìn đôi môi rồi nhìn lên đôi mắt, so hai chỗ nhé.", None),
 ], fb="Đôi môi thường lộ ra cảm xúc mà người ta không định nói.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bạn thử nhìn đôi môi và đôi mắt cùng lúc nhé. Hai phần ấy có đang nói cùng một điều không?", [
    ("Có", "Bạn thấy mắt và miệng nói cùng một điều: gương mặt nhất quán, dễ đọc hơn.", b("BRANCH_3A")),
    ("Không", "Bạn thấy mắt và miệng nói hai điều khác nhau: một ánh nhìn xa, một đôi môi khép chặt.", q("Q2A.4_C")),
    ("Mình không chắc", "Không chắc cũng không sao: gương mặt này vốn được vẽ để khó đọc, mình cứ nhìn tiếp nhé.", q("Q2A.4_C")),
 ], fb="So từng phần của gương mặt giúp mình thấy những lớp cảm xúc khác nhau."),
 "Q2A.4_C": Q("Khi mắt và miệng nói hai điều khác nhau, gương mặt có vẻ như đang giữ lại điều gì đó. Bạn nghĩ đó có thể là gì?", [
    ("Một nỗi lo", "Bạn nghĩ tới một nỗi lo: môi mím lại mà mắt vẫn nhìn xa, như người đang lo một điều chưa tới.", None),
    ("Một kỷ niệm", "Bạn nghĩ tới một kỷ niệm: ánh mắt trôi đi nơi khác như đang quay về một điều đã qua.", None),
    ("Một tính toán công việc", "Bạn nghĩ tới công việc: vẻ chăm chú, không biểu lộ như của một người đang tính toán.", None),
    ("Không giữ gì, chỉ là vẻ mặt tự nhiên", "Bạn nghĩ ông không giữ gì: có người vốn có gương mặt kín đáo như vậy, không có gì phải giấu.", None),
 ], fb="Mỗi cách đoán là một câu chuyện bạn tự kể về người đàn ông này.", d=b("BRANCH_3A")),
 "Q2A.2_D": Q("Bạn thử nhìn gương mặt như nhìn một người lạ ngoài phố: gò má, nếp nhăn, sống mũi. Gương mặt ấy có điểm gì khiến bạn chú ý?", [
    ("Rất bình thường, không đẹp cũng không xấu", "Bạn thấy một gương mặt rất bình thường: không làm đẹp, không làm xấu, giống một người mình gặp ngoài phố.", None),
    ("Có vẻ từng trải", "Những nếp nhăn và làn da được vẽ kỹ gợi một người đã đi qua nhiều năm tháng.", None),
    ("Hiền lành", "Bạn thấy vẻ hiền lành: nét mặt không gay gắt, không kiêu ngạo, đôi mắt không sắc lạnh.", None),
    ("Có vẻ mệt mỏi", "Bạn thấy vẻ mệt mỏi: vùng quanh mắt sẫm lại, gò má hơi hóp, như một người đã làm việc lâu.", None),
 ], fb="Nhìn một gương mặt như một người thật là cách tốt để bắt đầu.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Họa sĩ đã không làm gương mặt ấy đẹp hơn ngoài đời. Theo bạn, vẽ một người đúng như họ vốn là thì được gì và mất gì?", [
    ("Được sự chân thật", "Bạn thấy được sự chân thật: gương mặt không tô vẽ khiến mình tin người này đã từng sống thật.", None),
    ("Được cảm giác gần gũi", "Bạn thấy được sự gần gũi: một gương mặt bình thường giống những người quanh mình hơn.", None),
    ("Mất đi vẻ trang trọng", "Bạn thấy mất đi vẻ trang trọng: không được tô đẹp, bức chân dung có thể bớt vẻ oai nghiêm.", None),
    ("Mình chưa nghĩ tới", "Câu hỏi này không dễ: bạn cứ để nó ở lại, nhìn tiếp gương mặt rồi quay lại nghĩ sau nhé.", None),
 ], fb="Vẽ thật hay vẽ đẹp là câu hỏi mà rất nhiều họa sĩ đã phải chọn.", d=q("Q2A.4_D"),
    **trig("Người dùng hỏi vì sao vẽ chân thật, không tô đẹp, hay vì sao bức tranh quan trọng", "C7")),
 "Q2A.4_D": Q("Bạn đã nhìn kỹ những nét mặt của ông. Bạn có muốn nhìn gần thêm vào đôi mắt không?", [
    ("Có", "Bạn muốn nhìn gần đôi mắt: mình cùng tìm điểm sáng nhỏ và ánh ướt trong lòng mắt nhé.", q("Q2A.2_A")),
    ("Mình muốn đi tiếp", "Bạn muốn đi tiếp: mình cùng ghép những gì đã thấy trên gương mặt lại với nhau nhé.", b("BRANCH_3A")),
 ], fb="Nhìn lại một chỗ lần thứ hai đôi khi cho thấy điều lần đầu bỏ qua."),
}

b2b = {
 "Q2B.1": Q("Giờ mình rời gương mặt để nhìn những gì ông mặc nhé. Trong trang phục của ông, điều gì nổi bật nhất với bạn?", [
    ("Chiếc khăn xanh lục quấn trên đầu", "Bạn để ý chiếc khăn: khối xanh lục quấn quanh đầu chiếm gần hết phần trên bức tranh.", q("Q2B.2_A")),
    ("Dải khăn buông dài xuống trước ngực", "Bạn để ý dải khăn: chạy từ trên đầu xuống trước ngực, gần tới bờ tường, một đường dọc rất dài.", q("Q2B.2_B")),
    ("Chiếc áo đỏ", "Bạn để ý chiếc áo đỏ: mảng màu ấm nhất tranh, nằm giữa khăn xanh và bờ tường xám.", q("Q2B.2_CD")),
    ("Viền lông ở cổ áo", "Bạn để ý viền lông: một dải lông nâu mềm ở cổ áo, chi tiết nhỏ ngay dưới cằm ông.", q("Q2B.2_CD")),
 ], fb="Trang phục thường kể khá nhiều về người mặc."),
 "Q2B.2_A": Q("Bạn thử nhìn những nếp vải của chiếc khăn quấn quanh đầu. Chiếc khăn trông như thế nào với bạn?", [
    ("Dày và ấm", "Bạn thấy chiếc khăn dày và ấm: những nếp vải dày, mềm làm nó trông như len thật.", None),
    ("Gọn gàng, cẩn thận", "Bạn thấy sự gọn gàng: khăn quấn khít quanh đầu, không một lọn tóc nào lòi ra.", None),
    ("Khá cầu kỳ", "Bạn thấy sự cầu kỳ: vòng khăn cuộn quanh đầu, thêm dải vải dài buông xuống bên trái.", None),
    ("Hơi nặng nề", "Bạn thấy hơi nặng nề: khối khăn lớn so với gương mặt như đè xuống phía trên đầu ông.", None),
 ], fb="Nhìn chất liệu là một cách để cảm nhận bức tranh bằng cả xúc giác.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Chiếc khăn ôm sát quanh đầu và che gần hết mái tóc. Nó khiến gương mặt ông trông ra sao?", [
    ("Nổi bật hơn", "Bạn thấy gương mặt nổi bật hơn: khối xanh tối bao quanh làm làn da sáng nổi hẳn lên.", None),
    ("Nhỏ lại", "Bạn thấy gương mặt nhỏ lại: chiếc khăn lớn bao quanh khiến khuôn mặt như thu bé đi.", None),
    ("Nghiêm hơn", "Bạn thấy gương mặt nghiêm hơn: không thấy tóc, khuôn mặt gọn lại và bớt mềm.", None),
    ("Không ảnh hưởng nhiều", "Với bạn, gương mặt tự nó đã đủ mạnh: chiếc khăn chỉ là khung, không đổi vẻ mặt.", None),
 ], fb="Chiếc khăn như một khung tranh nhỏ ôm lấy gương mặt.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi đây là mũ gì, khăn gì, trang phục thời nào", "C9")),
 "Q2B.2_B": Q("Mình đã phóng to dải khăn xanh buông xuống bên trái trên màn hình rồi đó. Bạn thử đưa mắt theo nó, từ trên đầu xuống tới bàn tay. Đường đi của dải khăn khiến bạn để ý điều gì?", [
    ("Nó nối phần đầu với bờ tường", "Bạn thấy dải khăn như một sợi dây: nối phần đầu phía trên với bờ tường có chữ phía dưới.", None),
    ("Nó dẫn mắt mình xuống dòng chữ", "Bạn thấy dải khăn dẫn mắt: đi theo nó từ trên xuống, mắt dừng ngay ở dòng chữ trên đá.", None),
    ("Nó làm dáng người dài hơn", "Bạn thấy dải khăn làm dáng người dài hơn: một đường dọc khiến hình người thon và cao lên.", None),
    ("Trước đó mình không để ý", "Chưa để ý cũng dễ hiểu: dải khăn khá tối, bạn thử dò theo nó từ đỉnh đầu xuống nhé.", None),
 ], fb="Những đường dài trong tranh thường dẫn mắt người xem đi.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Mình thử tưởng tượng dải khăn ấy bị cắt bỏ. Bức tranh sẽ thiếu đi điều gì?", [
    ("Một đường nối từ trên xuống dưới", "Bạn thấy sẽ mất một đường nối: không có dải khăn, gương mặt và bờ tường như hai phần tách rời.", None),
    ("Một mảng xanh cân với màu đỏ", "Bạn thấy sẽ mất một mảng xanh: dải khăn nằm cạnh áo đỏ, bỏ đi thì màu đỏ sẽ lấn át.", None),
    ("Không thiếu gì nhiều", "Với bạn, dải khăn chỉ là một chi tiết phụ: bức tranh vẫn đứng vững khi thiếu nó.", None),
    ("Khó hình dung", "Khó hình dung cũng cho thấy dải khăn đã thành một phần quen mắt của dáng người ấy.", None),
 ], fb="Thử bỏ đi một chi tiết là cách để thấy nó làm gì trong bức tranh.", d=b("BRANCH_3C")),
 "Q2B.2_CD": Q("Mình đã phóng to cổ áo trên màn hình rồi đó: chiếc áo đỏ và viền lông nâu ngay dưới cằm. Bạn có cảm giác như sờ được chất liệu không?", [
    ("Có, trông rất thật", "Bạn thấy rất thật: lớp lông ở cổ và nếp vải đỏ được vẽ đủ kỹ để gợi cảm giác chạm vào.", None),
    ("Một chút", "Bạn thấy một chút: lớp lông nâu ở cổ gợi sự mềm, dù áo đỏ được vẽ đơn giản hơn.", None),
    ("Không lắm", "Áo đỏ được vẽ đơn giản hơn gương mặt khá nhiều, nên cảm giác ấy có thể mờ hơn.", None),
 ], fb="Cảm giác chạm được vào chất liệu là điều nhiều bức tranh xưa cố gắng tạo ra.", d=q("Q2B.3_CD")),
 "Q2B.3_CD": Q("Màu đỏ của áo nằm cạnh màu xanh lục của khăn, trên một nền gần như đen. Hai màu ấy cùng tạo cảm giác gì?", [
    ("Sang trọng", "Bạn thấy sự sang trọng: hai màu đậm, trầm đặt cạnh nhau trên một nền gần như đen.", None),
    ("Ấm áp", "Bạn thấy hơi ấm: màu đỏ làm phần thân ông ấm lên giữa khoảng tối xung quanh.", None),
    ("Nổi bật, rực rỡ", "Bạn thấy sự rực rỡ: đỏ và xanh lục đặt cạnh nhau làm cả hai cùng nổi lên.", None),
    ("Hơi đối chọi", "Bạn thấy sự đối chọi: hai màu tương phản mạnh như đang kéo mắt về hai phía.", None),
 ], fb="Cách hai màu đứng cạnh nhau thay đổi cả cảm giác của bức tranh.", d=q("Q2B.4_CD")),
 "Q2B.4_CD": Q("Người ta thường đoán địa vị một người qua cách họ ăn mặc. Bạn nghĩ trang phục này cho biết gì về ông?", [
    ("Một người khá giả", "Bạn thấy một người khá giả: len, lông và màu nhuộm đậm là đồ của người có điều kiện.", None),
    ("Một người làm việc có vị trí", "Bạn thấy một người có chức phận: trang phục chỉn chu mà không phô trương, không trang sức.", None),
    ("Một người bình thường", "Không có trang sức hay chi tiết lộng lẫy nên ông có thể chỉ là người bình thường.", None),
    ("Không đoán được", "Không đoán được cũng hợp lý: trang phục chỉ là một manh mối, cuộn giấy trong tay là một manh mối khác.", None),
 ], fb="Trang phục là một manh mối, nhưng không bao giờ là toàn bộ câu chuyện.", d=b("BRANCH_3A"),
    conditional_next=[{"condition": "Người dùng muốn biết thời đại, địa vị, lịch sử của trang phục", "next": b("BRANCH_3D")}],
    **trig("Người dùng hỏi về trang phục, địa vị, thời đại", "C9")),
}

b2c = {
 "Q2C.1": Q("Mình cùng nhìn xuống góc dưới bên trái nhé, nơi có một bàn tay cầm cuộn giấy nhỏ. Điều gì ở đó khiến bạn tò mò nhất?", [
    ("Cách bàn tay nắm cuộn giấy", "Bạn để ý cách bàn tay nắm: những ngón tay khép quanh cuộn giấy, cử chỉ nhỏ có thể nói về tâm trạng.", q("Q2C.2_A")),
    ("Cuộn giấy trong tay ông", "Bạn để ý cuộn giấy: một vật nhỏ màu kem, vật duy nhất ông cầm trong cả bức tranh.", q("Q2C.2_BC")),
    ("Những nét chữ trên cuộn giấy", "Bạn để ý những nét chữ: vài nét nhỏ ở mặt ngoài cuộn giấy, rất dễ bị bỏ qua.", q("Q2C.2_BC")),
    ("Bàn tay đặt sát bờ tường", "Bạn để ý vị trí bàn tay: nằm ngay trên mép đá, như sắp chạm vào bờ tường phía dưới.", q("Q2C.2_D")),
 ], fb="Đồ vật trong tay nhân vật thường là một manh mối."),
 "Q2C.2_A": Q("Bạn thử nhìn các ngón tay đang ôm lấy cuộn giấy. Ông cầm nó như thế nào?", [
    ("Nắm chặt", "Bạn thấy ông nắm chặt: các ngón tay khép quanh cuộn giấy như không muốn buông ra.", None),
    ("Cầm hờ", "Bạn thấy ông cầm hờ: cuộn giấy nằm khá nhẹ trong tay, như sắp được đặt xuống.", None),
    ("Như đang định đưa cho ai", "Bạn thấy ông như định đưa cho ai: cuộn giấy chìa ra ở mép tranh, hướng về phía người xem.", None),
    ("Khó nói", "Khó nói cũng bình thường: bàn tay vẽ đơn giản hơn gương mặt, cử chỉ không rõ bằng nét mặt.", None),
 ], fb="Một cử chỉ nhỏ của bàn tay có thể đổi cả câu chuyện của bức tranh.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Bạn thử so bàn tay với gương mặt nhé. Bàn tay được vẽ kỹ như gương mặt hay đơn giản hơn?", [
    ("Gương mặt kỹ hơn hẳn", "Bạn thấy gương mặt kỹ hơn hẳn: có từng nếp da, còn bàn tay được vẽ đơn giản hơn nhiều.", None),
    ("Gần như nhau", "Với bạn, cả hai đều thật như nhau: bàn tay và gương mặt cùng thuộc về một con người.", None),
    ("Mình không để ý trước đó", "Giờ để ý rồi, bạn sẽ thấy mắt mình luôn bị kéo về gương mặt hơn là bàn tay.", None),
 ], fb="Chỗ nào được vẽ kỹ hơn thường là chỗ họa sĩ muốn mình nhìn lâu hơn.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu ông buông cuộn giấy ra, để bàn tay trống không, bạn nghĩ bức chân dung sẽ kể về ông ít đi hay nhiều hơn?", [
    ("Ít đi, cuộn giấy là một manh mối", "Bạn thấy bức tranh sẽ kể ít đi: không có cuộn giấy, mình mất một gợi ý về con người ông.", None),
    ("Nhiều hơn, mình sẽ nhìn gương mặt kỹ hơn", "Bạn thấy bức tranh sẽ kể nhiều hơn: bớt một vật, mắt mình sẽ dồn hết vào gương mặt.", None),
    ("Không khác mấy", "Với bạn, gương mặt đã kể đủ về ông: cuộn giấy có hay không cũng không đổi nhiều.", None),
 ], fb="Thử bỏ đi một vật là cách để thấy vật ấy quan trọng thế nào.", d=b("BRANCH_3B")),
 "Q2C.2_BC": Q("Mình đã phóng to cuộn giấy trong tay ông trên màn hình rồi đó: màu kem, cuộn tròn, có vài nét chữ ở mặt ngoài. Bạn đoán đó là gì?", [
    ("Một lá thư", "Bạn đoán một lá thư: cuộn lại, có chữ ở mặt ngoài, như một lời nhắn còn chưa mở.", None),
    ("Giấy tờ công việc", "Bạn đoán giấy tờ công việc: một cuộn giấy là thứ người làm sổ sách hay mang theo.", None),
    ("Một bài thơ hay bản nhạc", "Bạn đoán một bài thơ hay bản nhạc: những trang viết của người sáng tác cũng hay được cuộn lại như vậy.", None),
    ("Không đoán được", "Không đoán được cũng hợp lý: những nét chữ quá nhỏ để đọc, cuộn giấy vẫn giữ kín điều nó chứa.", None),
 ], fb="Đoán xem vật trong tay là gì là cách mình bắt đầu đoán người cầm nó là ai.", d=q("Q2C.3_BC"),
    **trig("Người dùng hỏi cuộn giấy là gì, ông cầm gì", "C10")),
 "Q2C.3_BC": Q("Những nét chữ lại nằm ở mặt ngoài cuộn giấy, nơi ai cũng có thể thấy. Bạn nghĩ vì sao họa sĩ để người xem thấy những nét chữ ấy?", [
    ("Để người xem tò mò", "Bạn nghĩ để người xem tò mò: vài nét chữ đọc không ra là cách giữ người xem đứng lại lâu hơn.", None),
    ("Như một manh mối về danh tính", "Bạn nghĩ đó là manh mối về danh tính: chữ trên giấy tờ thường là tên hay chức phận của ai đó.", None),
    ("Chỉ là chi tiết cho giống thật", "Bạn nghĩ đó chỉ là chi tiết cho giống thật: một cuộn giấy có chữ trông thật hơn một cuộn giấy trắng.", None),
    ("Mình chưa biết", "Chưa biết là câu trả lời rất thật: những nét chữ ấy quá nhỏ để ai đọc được từ xa.", None),
 ], fb="Một chi tiết lạ thường là chỗ đáng dừng lại.", d=q("Q2C.4_BC")),
 "Q2C.4_BC": Q("Một vật nhỏ trong tay đôi khi gợi ra nghề nghiệp của người cầm nó. Bạn nghĩ cuộn giấy gợi ông làm công việc gì?", [
    ("Làm giấy tờ, sổ sách", "Bạn nghĩ tới việc giấy tờ, sổ sách: một người làm giấy tờ cầm cuộn giấy là hình ảnh rất tự nhiên.", None),
    ("Viết thư, giao thiệp", "Bạn nghĩ tới việc viết thư, giao thiệp: người hay đưa tin cũng hay cầm giấy cuộn trong tay.", None),
    ("Sáng tác thơ hay nhạc", "Bạn nghĩ tới việc sáng tác: một người làm thơ hay soạn nhạc cũng có thể cầm trang giấy của mình.", None),
    ("Không gợi được gì", "Không gợi được gì cũng là một cách nhìn: có khi cuộn giấy chỉ là cuộn giấy.", None),
 ], fb="Mỗi cách đoán nghề nghiệp mở ra một câu chuyện khác về người đàn ông.", d=b("BRANCH_3A"),
    conditional_next=[{"condition": "Người dùng muốn biết người đàn ông thật sự là ai, làm nghề gì", "next": b("BRANCH_3D")}],
    **trig("Người dùng hỏi người đàn ông là ai, làm nghề gì", "C1", "C10")),
 "Q2C.2_D": Q("Bàn tay đặt ngay trên mép bờ tường, như sắp chạm vào đá. Vị trí ấy tạo cho bạn cảm giác gì?", [
    ("Ông đang tựa vào bờ tường", "Bạn thấy ông tựa vào bờ tường: bàn tay sát mép đá làm bờ tường như một chỗ tựa thật.", None),
    ("Ông như đứng sau một quầy hay một bậc cửa", "Bạn thấy ông như đứng sau một bậc cửa: bờ tường đá giống một bậc cửa sổ hay một mặt quầy.", None),
    ("Ông như ở rất gần mình", "Bạn thấy ông như ở rất gần mình: bàn tay sát mép tranh làm ông như bước ra phía người xem.", None),
    ("Không có cảm giác gì đặc biệt", "Với bạn, bàn tay chỉ là một chi tiết nhỏ: mắt bạn vẫn quay về gương mặt phía trên.", None),
 ], fb="Vị trí của bàn tay cho biết nhân vật đứng ở đâu so với mình.", d=q("Q2C.3_D")),
 "Q2C.3_D": Q("Bàn tay và cuộn giấy nằm ngay trên những dòng chữ khắc trên đá. Bạn có muốn nhìn tiếp bờ tường ấy không?", [
    ("Có", "Bạn muốn nhìn tiếp bờ tường: mình cùng nhìn xuống dải đá xám có chữ ngay dưới bàn tay nhé.", b("BRANCH_2D")),
    ("Mình muốn đi tiếp", "Bạn muốn đi tiếp: mình cùng nghĩ về khoảng cách giữa bạn và người đàn ông trong tranh nhé.", b("BRANCH_3B")),
 ], fb="Các chi tiết trong tranh thường dẫn sang nhau."),
}

b2d = {
 "Q2D.1": Q("Mình cùng nhìn xuống dải đá xám chạy ngang phần dưới bức tranh nhé. Ở bờ tường này, điều gì bạn thấy trước tiên?", [
    ("Dòng chữ lớn trên bờ tường", "Bạn để ý dòng chữ lớn: những con chữ to nhất tranh nằm ngay giữa bờ tường đá.", q("Q2D.2_A")),
    ("Hai dòng chữ nhỏ trên và dưới", "Bạn để ý hai dòng chữ nhỏ: một dòng phía trên, một dòng sát mép dưới, rất dễ bị bỏ qua.", q("Q2D.2_B")),
    ("Vết nứt và những chỗ sứt mẻ", "Bạn để ý vết nứt: một đường nứt chạy chéo qua đá và những chỗ mép bị sứt mẻ.", q("Q2D.2_C")),
    ("Việc đá chắn ngang trước người đàn ông", "Bạn để ý vị trí bờ tường: dải đá nằm ngang chắn giữa người đàn ông và người xem.", q("Q2D.2_D")),
 ], fb="Bờ tường đá chiếm cả phần dưới bức tranh, một phần nhiều người lướt qua quá nhanh."),
 "Q2D.2_A": Q("Mình đã phóng to dòng chữ lớn trên màn hình rồi đó. Bạn thử đọc chậm từng chữ: L-E-A-L S-O-U-V-E-N-I-R. Những con chữ ấy trông như được khắc vào đá hay viết lên đá?", [
    ("Như khắc sâu vào đá", "Bạn thấy chữ như khắc sâu: mép chữ có chỗ sáng chỗ tối, như có độ sâu lõm vào đá.", None),
    ("Như viết bằng sơn lên đá", "Bạn thấy chữ như viết bằng sơn: nhìn kỹ, các nét cũng có thể là nét vẽ phẳng trên mặt đá.", None),
    ("Mình không phân biệt được", "Không phân biệt được: mắt bạn đang bị bức tranh đánh lừa, chữ vẽ mà trông như chữ khắc.", None),
 ], fb="Đọc chậm từng chữ là cách nhìn mà ít người kiên nhẫn làm.", d=q("Q2D.3_A"),
    **trig("Người dùng nhắc tới chữ trông như khắc thật, như thật, kỹ thuật", "C6")),
 "Q2D.3_A": Q("Mình đã phóng to thêm mấy chữ đầu trên màn hình rồi đó. Bạn thử nhìn vào mép các nét, nơi ánh sáng và bóng gặp nhau. Điều gì khiến chữ trông có chiều sâu?", [
    ("Bóng tối bên trong nét chữ", "Bạn chọn bóng tối trong nét: một vệt tối trong lòng nét là thứ khiến chữ như lõm vào đá.", None),
    ("Mép chữ sáng hơn", "Bạn chọn mép chữ sáng: viền sáng ở mép nét như ánh sáng đang chạm vào cạnh đá.", None),
    ("Màu đá xung quanh", "Bạn chọn màu đá xung quanh: mặt đá lốm đốm làm các nét chữ như nằm hẳn trong đá.", None),
    ("Mình không chắc", "Không chắc cũng không sao, chỉ cần biết mình đang bị mắt đánh lừa một chút.", None),
 ], fb="Một chút sáng, một chút tối đủ để biến mặt phẳng thành chiều sâu.", d=q("Q2D.4_A"),
    **trig("Người dùng nhắc tới kỹ thuật vẽ chữ, đánh lừa thị giác", "C6")),
 "Q2D.4_A": Q("Dòng chữ này lớn hơn hẳn mọi thứ khác trên bờ tường. Bạn nghĩ nó giống điều gì nhất?", [
    ("Một lời nhắn", "Bạn thấy một lời nhắn: một dòng chữ lớn đặt ngay trước mặt người xem, như được viết cho mình đọc.", None),
    ("Một cái tên", "Bạn thấy một cái tên: chữ lớn khắc trên đá thường là tên người hay tên một nơi chốn.", None),
    ("Một lời đề tặng", "Bạn thấy một lời đề tặng: đặt ở chỗ trang trọng nhất, ngay dưới người được vẽ.", None),
    ("Một câu khắc trên bia đá", "Bạn thấy một câu khắc trên bia: đá, chữ khắc, vết nứt cùng gợi tới một tấm bia đá.", None),
 ], fb="Mỗi cách hiểu cho dòng chữ là một cách đọc khác cho cả bức tranh.", d=b("BRANCH_3C"),
    conditional_next=[{"condition": "Người dùng hỏi dòng chữ nghĩa là gì, viết gì", "next": b("BRANCH_3D")}],
    **trig("Người dùng hỏi dòng chữ nghĩa là gì", "C3")),
 "Q2D.2_B": Q("Mình đã phóng to dòng chữ nhỏ ngay trên chữ lớn trên màn hình rồi đó; sát mép dưới bờ tường còn một dòng nhỏ nữa. Hai dòng ấy có gì khác với dòng chữ lớn?", [
    ("Chữ nhỏ và mảnh hơn", "Bạn thấy chữ nhỏ và mảnh hơn: phải nhìn rất gần mới thấy, khác hẳn dòng chữ lớn ở giữa.", None),
    ("Kiểu chữ lạ, khó đọc", "Dòng phía trên dùng những chữ cái trông khá lạ, nhiều người không đọc được.", None),
    ("Như được cào nhẹ lên đá", "Bạn thấy hai dòng nhỏ như được cào nhẹ: nông hơn, như vết cào hơn là vết đục sâu.", None),
    ("Mình chưa nhìn ra", "Hai dòng này rất nhỏ: bạn thử phóng to bờ tường, tìm ngay trên và ngay dưới dòng chữ lớn nhé.", None),
 ], fb="Phân biệt các dòng chữ là bước đầu để hiểu bờ tường đang nói gì.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ba dòng chữ có ba cỡ khác nhau. Nếu phải đoán, bạn nghĩ dòng nào chứa điều quan trọng nhất?", [
    ("Dòng lớn ở giữa", "Bạn chọn dòng lớn ở giữa: chữ to nhất, đặt giữa nhất thường là điều người ta muốn nói rõ nhất.", None),
    ("Dòng nhỏ phía trên", "Bạn chọn dòng nhỏ phía trên: những chữ cái lạ, khó đọc có thể là điều chỉ người trong cuộc hiểu.", None),
    ("Dòng dưới cùng", "Bạn chọn dòng dưới cùng: chỗ thấp nhất, sát mép, thường là nơi ghi tên người làm ra tác phẩm.", None),
    ("Cả ba như nhau", "Bạn thấy cả ba như nhau: có khi ba dòng phải đọc cùng nhau mới thành một ý trọn vẹn.", None),
 ], fb="Kích thước chữ cũng là một cách họa sĩ sắp đặt điều gì nói to, điều gì nói nhỏ.", d=q("Q2D.4_B")),
 "Q2D.4_B": Q("Những dòng chữ khiến bức chân dung như đang nói với người xem. Bạn có muốn biết ba dòng chữ ấy viết gì không?", [
    ("Có, mình muốn biết", "Bạn muốn biết ba dòng chữ viết gì: mình cùng tìm hiểu câu chuyện phía sau chúng nhé.", b("BRANCH_3D")),
    ("Để sau, mình muốn nhìn tiếp bờ tường", "Bạn muốn nhìn tiếp bờ tường: mình cùng tìm vết nứt và những chỗ đá sứt mẻ nhé.", q("Q2D.2_C")),
 ], fb="Muốn biết thêm hay muốn nhìn thêm đều là cách đi tiếp tốt."),
 "Q2D.2_C": Q("Mình đã phóng to một đoạn bờ tường trên màn hình rồi đó: có một vết nứt chạy chéo qua đá và vài chỗ mép bị sứt. Những dấu vết ấy gợi cho bạn cảm giác gì?", [
    ("Cũ kỹ, lâu đời", "Bạn thấy sự cũ kỹ: vết nứt và mép sứt làm bờ tường như đã đứng đó rất lâu.", None),
    ("Mong manh", "Bạn thấy sự mong manh: một bờ đá đã nứt như đang vỡ dần theo thời gian.", None),
    ("Như một tấm bia ngoài trời", "Bạn thấy một tấm bia ngoài trời: đá nứt, chữ khắc, như đã qua bao mùa mưa nắng.", None),
    ("Trước đó mình không để ý", "Chưa để ý cũng dễ hiểu: vết nứt khá mảnh, bạn thử dò theo những đường chéo trên mặt đá nhé.", None),
 ], fb="Những dấu vết của thời gian thường làm bức tranh có thêm một lớp nghĩa.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Họa sĩ hoàn toàn có thể vẽ một bờ tường lành lặn. Bạn nghĩ vì sao ông chọn vẽ đá có vết nứt?", [
    ("Để trông thật hơn", "Bạn nghĩ để trông thật hơn: đá thật hiếm khi phẳng lì, vết nứt làm bờ tường đáng tin hơn.", None),
    ("Để gợi thời gian trôi qua", "Bạn nghĩ để gợi thời gian: vết nứt là dấu vết năm tháng, hợp với một dòng chữ như lời nhắn.", None),
    ("Để gợi một sự mất mát", "Bạn nghĩ để gợi mất mát: một thứ bền như đá mà cũng nứt có thể nói về điều đã mất.", None),
    ("Mình chưa nghĩ ra", "Câu hỏi này không có đáp án sẵn: bạn cứ giữ nó lại, nhìn tiếp những dòng chữ rồi nghĩ sau nhé.", None),
 ], fb="Một chi tiết được cố ý vẽ ra thường mang theo một ý.", d=b("BRANCH_3C"),
    **trig("Người dùng nhắc tới cái chết, tưởng niệm, bia mộ", "C5")),
 "Q2D.2_D": Q("Bờ tường nằm ngang ngay trước người đàn ông, giữa ông và người xem. Đứng trước bức tranh, bạn thấy bờ tường ấy giống như gì?", [
    ("Một bậc cửa sổ", "Bạn thấy một bậc cửa sổ: như ông đang đứng sau khung cửa, nhìn ra ngoài.", None),
    ("Một chiếc bàn", "Bạn thấy một chiếc bàn: như ông đứng sau bàn làm việc, cuộn giấy đặt ngay trên mặt bàn.", None),
    ("Một tấm bia", "Bạn thấy một tấm bia: đá có chữ khắc, có vết nứt, đặt ngay dưới chân dung.", None),
    ("Một ranh giới", "Bạn thấy một ranh giới: một đường đá mình không bước qua được, ông ở bên kia, mình ở bên này.", None),
 ], fb="Bờ tường quyết định khá nhiều khoảng cách giữa mình và người trong tranh.", d=q("Q2D.3_D")),
 "Q2D.3_D": Q("Mình thử tưởng tượng bỏ bờ tường đi, để người đàn ông đứng trên nền tối. Bạn cảm thấy ông gần mình hơn hay xa mình hơn?", [
    ("Gần hơn", "Bạn thấy ông gần hơn: không còn gì chắn ngang, ông như đứng ngay trước mặt mình.", None),
    ("Xa hơn", "Bạn thấy ông xa hơn: không có bờ tường để định vị, ông như trôi vào khoảng tối phía sau.", None),
    ("Không khác mấy", "Với bạn, gương mặt mới quyết định khoảng cách: bờ tường có hay không cũng không đổi nhiều.", None),
    ("Khó hình dung", "Khó hình dung: bờ tường đã gắn với bức tranh tới mức khó tưởng tượng ông đứng thiếu nó.", None),
 ], fb="Thử bỏ đi một phần lớn của tranh giúp thấy phần ấy làm được gì.", d=b("BRANCH_3C")),
}

b2e = {
 "Q2E.1": Q("Mình thử lùi lại một bước và nhìn cách mọi thứ được sắp xếp trong khung tranh nhé. Bạn cảm thấy bố cục bức tranh thế nào?", [
    ("Chật, người chiếm gần hết khung", "Bạn thấy sự chật: khung tranh hẹp, người đàn ông lấp gần kín, ít khoảng trống quanh ông.", None),
    ("Cân đối, vững vàng", "Bạn thấy sự vững vàng: bờ tường nằm ngang phía dưới như một cái nền đỡ cả hình người.", None),
    ("Hơi lệch về một bên", "Bạn thấy một hướng nghiêng: ông xoay người và nhìn sang trái, bức tranh như nghiêng theo ánh mắt.", None),
    ("Đơn giản, tập trung", "Bạn thấy sự tập trung: không đồ đạc, không phong cảnh, mọi thứ dồn vào một con người.", None),
 ], fb="Cách sắp xếp khung tranh ảnh hưởng tới cảm giác trước khi mình kịp nhận ra.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại vài mảng màu trên nền tối. Mảng màu nào kéo mắt bạn trước tiên?", [
    ("Đỏ của chiếc áo", "Bạn để ý mảng đỏ: màu áo là mảng ấm và lớn nhất, nằm ngay giữa tranh.", None),
    ("Xanh lục của chiếc khăn", "Bạn để ý mảng xanh lục: khối khăn ôm lấy phần đầu, ngay phía trên gương mặt sáng.", None),
    ("Xám của bờ tường", "Bạn để ý mảng xám: bờ tường là dải sáng và phẳng nhất, nằm ngang phía dưới.", None),
    ("Màu da sáng của gương mặt", "Bạn để ý màu da: gương mặt là chỗ sáng nhất tranh, mắt thường dừng lại ở đó trước tiên.", None),
 ], fb="Nheo mắt nhìn là một cách để thấy bộ khung màu của bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che gương mặt và chiếc khăn, chỉ để lại bàn tay, cuộn giấy và bờ tường đá trên màn hình. Khi chỉ còn phần ấy, bạn thấy nó giống gì?", [
    ("Một tấm bia có người đứng cạnh", "Bạn thấy bờ đá có chữ chiếm gần hết khung, bàn tay chỉ như của một người đứng sau tấm bia.", None),
    ("Một quầy giấy tờ", "Bạn thấy bàn tay cầm cuộn giấy tì trên mép đá, như một người đứng sau quầy làm việc.", None),
    ("Một lời nhắn chưa có người gửi", "Bạn để ý dòng chữ lớn vẫn còn đó, nhưng không còn gương mặt nào để biết ai muốn nói.", None),
    ("Mình không chắc", "Không sao, bạn thử nhìn bàn tay rồi nhìn dòng chữ lớn, xem phần nào giữ mắt mình lâu hơn nhé.", None),
 ], fb="Che gương mặt đi giúp mình thấy bờ tường và bàn tay tự kể được bao nhiêu.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
    ("Gương mặt", "Bạn tìm thấy gương mặt: nơi ánh sáng từ bên trái rơi xuống rõ nhất, trên trán và gò má.", q("Q2E.3_A")),
    ("Bàn tay và cuộn giấy", "Bạn tìm thấy bàn tay và cuộn giấy: một vùng sáng nhỏ màu kem ngay phía trên bờ tường.", q("Q2E.3_B")),
    ("Bờ tường đá", "Bạn tìm thấy bờ tường: dải đá xám sáng hơn hẳn nền tối phía trên nó.", q("Q2E.3_C")),
    ("Không chắc", "Không chắc cũng không sao, ánh sáng ở đây khá dịu: mình thử nhìn gần từng vùng nhé.", q("Q2E.3_D")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước."),
 "Q2E.3_A": Q("Ánh sáng chiếu từ bên trái và rơi lên gương mặt ông. Ánh sáng ấy khiến gương mặt trông như thế nào?", [
    ("Rõ từng đường nét", "Bạn thấy rõ từng đường nét: ánh sáng nghiêng làm nếp da, gò má, sống mũi hiện lên rõ.", None),
    ("Mềm mại", "Bạn thấy sự mềm mại: sáng chuyển sang tối trên má rất êm, không có đường ranh cứng.", None),
    ("Nghiêm hơn", "Bạn thấy vẻ nghiêm hơn: một bên mặt sáng, một bên tối làm vẻ mặt lắng lại.", None),
    ("Già dặn hơn", "Bạn thấy vẻ già dặn hơn: ánh sáng làm nếp nhăn hiện rõ, ông như lớn tuổi hơn.", None),
 ], fb="Ánh sáng là cách họa sĩ nặn khối cho gương mặt.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Cuộn giấy màu kem và bàn tay cũng bắt sáng, ngay dưới gương mặt. Bạn có thấy mắt mình đi từ gương mặt xuống bàn tay không?", [
    ("Có", "Bạn thấy mắt mình đi xuống: hai vùng sáng nối nhau, từ gương mặt xuống tới bàn tay.", None),
    ("Không, mắt mình dừng ở gương mặt", "Bạn thấy mắt mình dừng ở gương mặt: nó sáng hơn, chi tiết hơn, giữ mắt lại mạnh hơn bàn tay.", None),
 ], fb="Những vùng sáng thường nối với nhau thành một con đường cho mắt.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bờ tường đá sáng hơn nền nhưng tối hơn gương mặt. Theo bạn, ánh sáng trên bờ tường làm dòng chữ nổi lên hay chìm xuống?", [
    ("Nổi lên", "Bạn thấy chữ nổi lên: ánh sáng nhẹ trên đá làm những nét chữ lõm vào hiện rõ hơn.", None),
    ("Chìm xuống", "Bạn thấy chữ chìm xuống: có chỗ chữ nhỏ như hòa vào màu đá xám.", None),
    ("Vừa đủ để đọc", "Bạn thấy vừa đủ để đọc: đá đủ sáng cho chữ hiện ra mà không lấn át gương mặt phía trên.", None),
 ], fb="Ánh sáng trên bờ tường được tính sao cho không tranh chỗ với gương mặt.", d=q("Q2E.4")),
 "Q2E.3_D": Q("Nhìn gần đôi khi giúp mình thấy ánh sáng theo cách khác. Bạn thử phóng to gương mặt rồi tìm điểm sáng nhất. Điểm ấy ở đâu?", [
    ("Trán và gò má", "Bạn tìm thấy trán và gò má: hai chỗ hứng ánh sáng từ bên trái rõ nhất.", None),
    ("Đôi mắt", "Bạn tìm thấy đôi mắt: một điểm sáng nhỏ trong lòng mắt, chấm sáng nhỏ nhất mà rõ nhất.", None),
    ("Sống mũi", "Bạn tìm thấy sống mũi: một vệt sáng mảnh chạy dọc, làm gương mặt có khối.", None),
    ("Vẫn khó nói", "Khó nói cũng bình thường: ánh sáng trên gương mặt này khá đều, không có một điểm nào chói hẳn.", None),
 ], fb="Nhìn gần giúp mình thấy những điểm sáng mà nhìn xa bỏ qua.", d=q("Q2E.4")),
 "Q2E.4": Q("Nền phía sau gần như đen hoàn toàn, không có căn phòng hay phong cảnh nào. Nền tối ấy khiến bạn cảm thấy thế nào về người đàn ông?", [
    ("Ông nổi bật hẳn lên", "Bạn thấy ông nổi bật: không có gì phía sau, mọi sự chú ý dồn hết vào ông.", None),
    ("Ông như đứng một mình", "Bạn thấy ông như đứng một mình: khoảng tối trống trải khiến ông trông đơn độc.", None),
    ("Bức tranh yên tĩnh hơn", "Bạn thấy sự yên tĩnh: một nền không có chi tiết thừa làm bức tranh lặng hẳn đi.", None),
    ("Hơi lạnh lẽo", "Bạn thấy hơi lạnh lẽo: nền tối dày, không một chút ánh sáng, gợi cảm giác lạnh.", None),
 ], fb="Phần nền trống cũng là một lựa chọn của họa sĩ, không phải chỗ bị bỏ quên.", d=b("BRANCH_3C")),
}

cross = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Bạn đã nhìn cả gương mặt lẫn chiếc khăn và trang phục. Bạn nghĩ trang phục có làm gương mặt ông trông khác đi không?",
   "Mình thử tưởng tượng ông bỏ chiếc khăn xuống. Gương mặt ấy có còn giữ được vẻ trầm lặng như bây giờ không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Bạn đã nhìn gương mặt và bàn tay cầm cuộn giấy. Bạn nghĩ ánh mắt và cuộn giấy có cùng kể một câu chuyện không?",
   "Nếu ông đang nhìn về phía người sẽ nhận cuộn giấy, bạn nghĩ người đó là ai?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Bạn đã nhìn gương mặt và những dòng chữ trên bờ tường. Bạn nghĩ gương mặt và dòng chữ có cùng một tâm trạng không?",
   "Mình thử tưởng tượng bờ tường không có chữ nào. Gương mặt ông khi ấy có bớt bí ẩn đi không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Dải khăn buông xuống gần chạm tới bờ tường có chữ. Bạn nghĩ đó là tình cờ hay một cách nối hai phần với nhau?",
   "Nếu dải khăn được vén lên, bạn nghĩ mối liên hệ giữa người đàn ông và bờ tường có yếu đi không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Cả cuộn giấy lẫn bờ tường đều có chữ. Bạn nghĩ hai nơi có chữ ấy liên quan gì đến nhau?",
   "Nếu những nét chữ trên cuộn giấy là một cái tên, bạn có nghĩ nó liên quan tới dòng chữ trên đá không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Bạn đã nhìn gương mặt và cách ánh sáng chiếu lên nó. Ánh sáng có làm thay đổi cảm xúc bạn đọc được trên gương mặt không?",
   "Nếu ánh sáng chiếu từ bên phải thay vì bên trái, bạn nghĩ gương mặt ông sẽ trông khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Bạn đã nhìn bờ tường đá và nền tối phía trên. Hai phần ấy cùng tạo nên một không khí như thế nào?",
   "Nếu nền phía sau là một khung cửa sáng, bạn nghĩ bờ tường đá còn gợi cảm giác như một tấm bia không?"]},
]

# =============================================================================== STAGE 3
b3a = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại với nhau nhé. Dựa trên đó, bạn nghĩ người đàn ông đang ở trong trạng thái nào?", [
    ("Trầm tư", "Bạn thấy sự trầm tư: ánh mắt nhìn xa và đôi môi khép lại là dáng của một người đang nghĩ.", q("Q3A.2_A")),
    ("Bình thản", "Bạn thấy sự bình thản: không một nét căng nào trên gương mặt, mọi thứ đều lắng.", q("Q3A.2_B")),
    ("Buồn, có điều canh cánh", "Bạn thấy một nỗi buồn canh cánh: đôi mắt ươn ướt và bờ tường nứt vỡ cùng gợi điều ấy.", q("Q3A.2_C")),
    ("Kín đáo, giữ điều gì cho riêng mình", "Bạn thấy sự kín đáo: không nhìn mình, môi mím lại, như ông đang giữ điều gì cho riêng mình.", q("Q3A.2_D")),
    ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: gương mặt này không dễ gói vào một cảm xúc duy nhất.", q("Q3A.2_E")),
    ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật: gương mặt này vốn giữ kín điều nó nghĩ.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Mình cùng nghĩ về sự trầm tư một chút nhé. Theo bạn, ông có thể đang nghĩ về điều gì?", [
    ("Công việc đang dang dở", "Bạn nghĩ tới công việc dang dở: cuộn giấy trong tay như một việc còn chưa xong.", None),
    ("Một người thân", "Bạn nghĩ tới một người thân: ánh mắt nhìn đi nơi khác như đang hướng về một người.", None),
    ("Chính cuộc đời mình", "Bạn nghĩ tới chính cuộc đời ông: một gương mặt từng trải như vậy hợp với lúc nhìn lại đời mình.", None),
    ("Một điều đã qua", "Bạn nghĩ tới một điều đã qua: bờ tường cũ và ánh mắt xa xăm cùng gợi về quá khứ.", None),
 ], fb="Đoán điều nhân vật đang nghĩ là cách mình đặt mình vào vị trí của họ.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Bạn thử nhìn lại gương mặt với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn tin ông đang nghĩ ngợi?", [
    ("Ánh mắt nhìn xa", "Bạn chọn ánh mắt nhìn xa: một ánh mắt không dừng ở đâu là dấu hiệu rõ nhất của suy nghĩ.", None),
    ("Đôi môi mím", "Bạn chọn đôi môi mím: môi khép lại như người đang cân nhắc trước khi nói.", None),
    ("Vẻ mặt không biểu lộ", "Bạn chọn vẻ mặt không biểu lộ: khi không bày gì ra ngoài, người ta thường đang hướng vào trong.", None),
    ("Cả dáng người đứng yên", "Bạn chọn dáng người đứng yên: một dáng tĩnh lặng hoàn toàn cũng gợi sự suy tư.", None),
 ], fb="Tìm lại chi tiết trên tranh giúp cảm nhận của bạn có chỗ dựa.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bình thản trên một gương mặt có thể đến từ nhiều nguồn. Bạn nghĩ sự bình thản của ông đến từ đâu?", [
    ("Một cuộc sống ổn định", "Bạn nghĩ tới một cuộc sống ổn định: trang phục chỉn chu gợi một người không thiếu thốn.", None),
    ("Tính cách điềm đạm", "Bạn nghĩ tới tính cách: có những người vốn điềm đạm, gương mặt ấy hợp với kiểu người này.", None),
    ("Ông đang đứng yên để được vẽ", "Bạn nghĩ tới lúc đứng mẫu: đứng yên lâu cho họa sĩ vẽ cũng làm gương mặt người ta lắng xuống.", None),
    ("Mình không chắc", "Không chắc cũng không sao: sự bình thản đôi khi không cần lý do nào cả.", None),
 ], fb="Bình thản là một cảm xúc khó vẽ, vì nó gần như không có dấu hiệu nào.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Mình thử đặt hai cảm xúc cạnh nhau nhé. Theo bạn, sự bình thản và sự lạnh lùng có dễ bị nhầm với nhau không?", [
    ("Có, rất dễ", "Bạn thấy rất dễ nhầm: một gương mặt không biểu lộ có thể được đọc theo cả hai cách.", None),
    ("Không, chúng khác hẳn", "Bạn thấy chúng khác hẳn: với bạn, bình thản có hơi ấm còn lạnh lùng thì không.", None),
    ("Tùy người nhìn", "Bạn thấy tùy người nhìn: cảm xúc mình đọc được trên tranh luôn có một phần là của chính mình.", None),
 ], fb="Phân biệt các cảm xúc gần nhau là cách nhìn gương mặt tinh hơn.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Có những nỗi buồn không hiện ra thành nước mắt. Bạn nghĩ điều gì có thể khiến ông canh cánh?", [
    ("Một mất mát", "Bạn nghĩ tới một mất mát: dòng chữ như lời nhắn khắc trên đá có thể gợi về điều đã mất.", None),
    ("Một trách nhiệm nặng nề", "Bạn nghĩ tới một trách nhiệm: cuộn giấy trong tay như một gánh nặng ông đang mang.", None),
    ("Tuổi tác", "Bạn nghĩ tới tuổi tác: những nếp nhăn vẽ kỹ có thể gợi nỗi lo về những năm sắp tới.", None),
    ("Mình không đoán được", "Không đoán được cũng không sao: một nỗi buồn không rõ lý do vẫn là một nỗi buồn thật.", None),
 ], fb="Đoán nguồn gốc của một nỗi buồn là cách mình đồng cảm với nhân vật.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
    ("Đôi mắt ươn ướt", "Bạn chọn đôi mắt ươn ướt: ánh ướt trong lòng mắt là chi tiết gần nhất với một nỗi buồn.", q("Q3A.4")),
    ("Bờ tường nứt vỡ", "Bạn chọn bờ tường nứt vỡ: đá nứt có thể là cách nói về sự mất mát, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
    ("Nền tối phía sau", "Bạn chọn nền tối: khoảng tối bao quanh làm nỗi buồn như lan ra cả bức tranh.", q("Q3A.4")),
    ("Dòng chữ trên đá", "Một dòng chữ lớn như lời nhắn có thể mang theo nỗi nhớ, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Hãy thử tưởng tượng điều ông đang giữ lại cho riêng mình. Bạn nghĩ đó có thể là gì?", [
    ("Một bí mật trong công việc", "Bạn nghĩ tới một bí mật công việc: cuộn giấy có chữ như chỗ cất điều ấy.", None),
    ("Một tình cảm", "Bạn nghĩ tới một tình cảm: một điều không nói ra hợp với đôi môi khép chặt.", None),
    ("Một nỗi lo", "Bạn nghĩ tới một nỗi lo: nỗi lo giấu kín thường làm ánh mắt trôi đi nơi khác.", None),
    ("Không có gì cả", "Bạn nghĩ ông không giữ gì: có thể ông chỉ là người kín đáo, và mình đang tưởng tượng thêm.", None),
 ], fb="Tưởng tượng điều nhân vật giữ kín là một trong những niềm vui khi xem chân dung.", d=q("Q3A.3_D")),
 "Q3A.3_D": Q("Cảm giác ai đó đang giữ kín điều gì thường đến từ một chi tiết rất nhỏ. Với bạn, chi tiết ấy nằm ở đâu?", [
    ("Cuộn giấy có chữ", "Bạn chọn cuộn giấy: vài nét chữ không đọc được ở mặt ngoài, như một điều được giữ kín.", None),
    ("Đôi môi khép chặt", "Bạn chọn đôi môi khép chặt: hình ảnh quen thuộc của một người không nói ra.", None),
    ("Ánh mắt không nhìn mình", "Bạn chọn ánh mắt không nhìn mình: không nhìn vào mắt người đối diện cũng là một cách giữ khoảng cách.", None),
    ("Dòng chữ khó đọc trên đá", "Bạn chọn dòng chữ khó đọc: những chữ cái lạ trên đá như một lời chỉ dành cho người hiểu.", None),
 ], fb="Bạn đã tìm được chỗ bức tranh 'giữ bí mật' của nó.", d=b("BRANCH_3E")),
 "Q3A.2_E": Q("Một gương mặt có thể mang nhiều cảm xúc cùng lúc, như những lớp màu chồng lên nhau. Bạn nghĩ đó là những cảm xúc nào?", [
    ("Bình thản và buồn", "Bạn thấy bình thản và buồn: hai cảm xúc này có thể cùng nằm trên một gương mặt lặng im.", None),
    ("Nghiêm nghị và hiền lành", "Bạn thấy nghiêm nghị và hiền lành: vẻ nghiêm ở đôi môi và nét hiền ở đôi mắt cùng tồn tại.", None),
    ("Tự tin và mệt mỏi", "Bạn thấy tự tin và mệt mỏi: dáng đứng thẳng mà ánh mắt mỏi, hai điều đi cùng nhau.", None),
    ("Mình chưa gọi tên được", "Chưa gọi tên được cũng là thấy gương mặt này có nhiều lớp chồng lên nhau.", None),
 ], fb="Nhận ra nhiều lớp cảm xúc là một cách nhìn gương mặt rất tinh.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
    ("Nhìn lại gương mặt thêm lần nữa", "Bạn muốn nhìn lại gương mặt: đôi mắt và đôi môi vẫn còn nhiều điều để nhìn thêm.", b("BRANCH_2A")),
    ("Giữ nhiều khả năng", "Bạn giữ nhiều khả năng: một gương mặt kín đáo vốn cho phép nhiều cách đọc cùng lúc.", q("Q3A.6")),
    ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng: mình cùng nhìn bức tranh từ một góc khác, có khi sẽ thấy điều mới nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
    ("Liên hệ với bản thân mình", "Bạn chọn liên hệ với mình: mình cùng nghĩ về bạn và người đàn ông không nhìn bạn nhé.", b("BRANCH_3B")),
    ("Ý nghĩa của bờ tường và nền tối", "Bạn chọn bờ tường và nền tối: mình cùng nghĩ xem chúng làm gì cho người đàn ông nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một con người. Theo bạn, bức tranh này đang giữ lại điều gì?", [
    ("Một khoảnh khắc bình thường", "Bạn thấy một khoảnh khắc bình thường: một lúc ông đứng yên, nghĩ ngợi, như mọi ngày khác.", None),
    ("Dáng vẻ của ông lúc đó", "Bạn thấy dáng vẻ của ông: như một tấm ảnh giữ lại dung mạo của một người qua năm tháng.", None),
    ("Ký ức về ông", "Bạn thấy ký ức về ông: dòng chữ như lời nhắn trên đá khiến bức tranh rất giống một kỷ niệm.", None),
    ("Mình chưa chắc", "Chưa chắc cũng không sao: bức tranh vừa như chân dung vừa như tấm bia, câu hỏi còn mở.", None),
 ], fb="Điều một bức chân dung giữ lại thường là điều người đặt vẽ muốn không bị quên.", d=q("Q3A.6"),
    **trig("Người dùng nhắc tới ký ức, tưởng nhớ, người đã mất", "C5")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn gương mặt này, bạn nghĩ họ có thấy giống bạn không?", [
    ("Có lẽ giống", "Bạn nghĩ người khác cũng thấy giống: có những cảm xúc trên gương mặt đủ rõ để nhiều người cùng thấy.", None),
    ("Có lẽ khác", "Bạn nghĩ người khác sẽ thấy khác: một gương mặt khó đoán sẽ được mỗi người đọc một kiểu.", None),
    ("Mỗi người sẽ thấy một kiểu", "Bạn nghĩ mỗi người một kiểu: đó cũng là điều khiến xem tranh cùng người khác thú vị.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Bạn vừa nghĩ đến cả cách người khác nhìn bức tranh. Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn theo một hướng khác?", [
    ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình: nó đã dựa vào những chi tiết bạn tự thấy, như ánh mắt và dòng chữ.", S4),
    ("Thử nhìn theo hướng khác", "Bạn muốn thử hướng khác: mình cùng nhìn lại bức tranh từ một góc chưa đi qua nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

b3b = {
 "Q3B.1": Q("Mình thử nghĩ về chính bạn, người đang đứng trước bức chân dung này nhé. Khi ông không nhìn bạn, bạn cảm thấy mối quan hệ giữa hai người thế nào?", [
    ("Mình như người lạ đi ngang qua", "Bạn thấy mình như người lạ đi ngang qua: một người không nhìn mình dễ khiến mình thấy như khách qua đường.", q("Q3B.2_A")),
    ("Mình như người được ông nhờ ghi nhớ", "Dòng chữ lớn ngay trước mặt người xem có thể khiến mình thấy như được nhờ nhớ.", q("Q3B.2_B")),
    ("Có một khoảng cách khó vượt qua", "Bạn thấy một khoảng cách khó vượt: bờ tường và ánh mắt nhìn đi nơi khác cùng tạo ra nó.", q("Q3B.2_C")),
    ("Không cảm thấy mối quan hệ cụ thể", "Không cảm thấy gì đặc biệt cũng là một vị trí: đứng trước tranh, nhìn ông như ông vốn là.", q("Q3B.2_D")),
 ], fb="Mỗi bức chân dung đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Như thể bạn đang lặng lẽ quan sát một người không biết mình ở đó. Bạn có muốn biết ông đang nghĩ gì không?", [
    ("Có, rất muốn", "Bạn rất muốn biết: sự tò mò ấy chính là sợi dây giữa bạn và người trong tranh.", None),
    ("Không, mình thích để vậy", "Bạn thích để vậy: để một người giữ suy nghĩ của riêng họ cũng là một cách tôn trọng.", None),
    ("Mình đoán được phần nào", "Bạn đoán được phần nào: ánh mắt, đôi môi, cuộn giấy bạn đã nhìn đủ để đoán một phần.", None),
 ], fb="Tò mò hay không, mình vẫn đang có một mối liên hệ với ông.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bức tranh là một lời nhờ ghi nhớ, bạn sẽ nhớ điều gì về người đàn ông này?", [
    ("Ánh mắt của ông", "Bạn sẽ nhớ ánh mắt: một ánh nhìn xa, ươn ướt là thứ dễ ở lại trong đầu nhất.", None),
    ("Vẻ ngoài bình dị", "Bạn sẽ nhớ vẻ ngoài bình dị: nhớ một người qua vẻ bình thường của họ cũng là một cách nhớ rất thật.", None),
    ("Cuộn giấy trong tay", "Bạn sẽ nhớ cuộn giấy: một chi tiết nhỏ mà rất riêng của ông.", None),
    ("Dòng chữ trên đá", "Bạn sẽ nhớ dòng chữ trên đá: những con chữ lớn được đặt ở đó như để người xem nhớ.", None),
 ], fb="Điều mình chọn để nhớ nói lên nhiều về chính mình.", d=q("Q3B.3_B")),
 "Q3B.3_B": Q("Mình hỏi một câu riêng hơn nhé: nếu được vẽ một bức chân dung để người khác nhớ tới, bạn muốn có dòng chữ nào bên dưới?",
    fb="Mình ghi lại dòng chữ của bạn. Đó cũng là một cách để thấy bức tranh này gần với mình hơn.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bạn thử gọi tên khoảng cách ấy nhé. Theo bạn, khoảng cách giữa mình và ông đến từ đâu?", [
    ("Bờ tường chắn phía trước", "Bạn thấy khoảng cách ở bờ tường: dải đá nằm ngang chắn giữa ông và mình.", None),
    ("Ánh mắt nhìn đi chỗ khác", "Bạn thấy khoảng cách ở ánh mắt: một ánh nhìn không gặp mắt mình là khoảng cách rõ nhất.", None),
    ("Gần sáu trăm năm thời gian", "Bức tranh được vẽ năm 1432, gần sáu thế kỷ trước, đó cũng là một khoảng cách lớn.", None),
    ("Nền tối quanh ông", "Bạn thấy khoảng cách ở nền tối: khoảng đen như tách ông ra khỏi thế giới của mình.", None),
 ], fb="Gọi tên được khoảng cách là bước đầu để thấy cách nó được tạo ra.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng ông có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
    ("Đừng quên tôi", "Bạn nghe câu \"đừng quên tôi\": rất gần với dòng chữ lớn trên bờ tường.", None),
    ("Hãy đọc cuộn giấy này", "Bạn nghe câu \"hãy đọc cuộn giấy này\": cuộn giấy chìa ra ở mép tranh như đang chờ được đọc.", None),
    ("Tôi chỉ là một người bình thường", "Bạn nghe câu \"tôi chỉ là một người bình thường\": hợp với vẻ ngoài bình dị của ông.", None),
    ("Mình không đoán được", "Một người kín đáo như vậy thật khó đoán lời: có lẽ chính sự im lặng của ông đã là một câu trả lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng ông quay lại nhìn thẳng vào bạn. Khi đó, mối quan hệ giữa hai người thay đổi thế nào?", [
    ("Gần gũi hơn", "Bạn thấy sẽ gần gũi hơn: một ánh nhìn thẳng có thể xóa đi phần lớn khoảng cách.", None),
    ("Khó xử hơn", "Bạn thấy sẽ khó xử hơn: bị một người lạ nhìn thẳng có khi khiến mình lúng túng.", None),
    ("Như đang trò chuyện", "Bạn thấy như đang trò chuyện: khi hai ánh mắt gặp nhau, bức tranh như thành một cuộc nói chuyện.", None),
    ("Không thay đổi", "Với bạn, khoảng cách không nằm ở ánh mắt: bờ tường và thời gian vẫn còn đó.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

b3c = {
 "Q3C.1": Q("Người đàn ông ở phía sau, bờ tường đá ở phía trước, xung quanh là nền tối. Bạn nghĩ bờ tường và nền tối có vai trò gì?", [
    ("Chỉ để làm nổi người đàn ông", "Bạn thấy chúng làm nổi người đàn ông: nền tối và bờ tường đơn giản để ông là trung tâm.", q("Q3C.2_A")),
    ("Tạo một ranh giới giữa ông và người xem", "Bạn thấy một ranh giới: bờ tường như một đường ranh, ông ở bên kia, mình ở bên này.", q("Q3C.2_B")),
    ("Biến bức tranh thành một nơi để tưởng nhớ", "Bạn thấy một nơi tưởng nhớ: đá có chữ khắc, có vết nứt, rất gần với một tấm bia.", q("Q3C.2_C")),
 ], fb="Những gì quanh nhân vật thường kể phần câu chuyện mà nhân vật không nói."),
 "Q3C.2_A": Q("Hãy tưởng tượng phía sau ông là một căn phòng đầy đồ đạc. Bức chân dung sẽ khác đi thế nào?", [
    ("Kể được nhiều hơn về ông", "Bạn thấy bức chân dung sẽ kể nhiều hơn: đồ đạc quanh một người cho biết nghề nghiệp, gia cảnh.", None),
    ("Mất đi sự tập trung", "Bạn thấy sẽ mất sự tập trung: nhiều thứ hơn thì gương mặt sẽ bớt nổi bật.", None),
    ("Bớt bí ẩn", "Bạn thấy sẽ bớt bí ẩn: biết ông ở đâu, làm gì, phần khó đoán sẽ mỏng đi.", None),
    ("Không khác mấy", "Với bạn, gương mặt vẫn sẽ là trung tâm: đồ đạc có nhiều tới đâu cũng không lấn được.", None),
 ], fb="Thử thêm vào một thứ là cách để thấy sự trống trải hiện tại có ý nghĩa gì.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Một ranh giới vừa ngăn cách vừa giữ khoảng cách an toàn. Bạn nghĩ bờ tường đang giữ khoảng cách cho ai: người đàn ông hay người xem?", [
    ("Người đàn ông", "Bạn thấy bờ tường giữ khoảng cách cho ông: che chắn, giữ ông trong thế giới riêng.", None),
    ("Người xem", "Bạn thấy bờ tường giữ khoảng cách cho người xem: giữ mình đứng ở bên ngoài, đủ xa để nhìn.", None),
    ("Cả hai", "Bạn thấy cho cả hai: một ranh giới thường có tác dụng cho cả hai phía.", None),
    ("Không ai cả", "Với bạn, bờ tường chỉ là chỗ để khắc chữ: không giữ khoảng cách cho ai cả.", None),
 ], fb="Ranh giới trong tranh thường là ranh giới giữa hai thế giới.", d=q("Q3C.6")),
 "Q3C.2_C": Q("Nếu bức tranh là một nơi để tưởng nhớ, bạn nghĩ bờ tường đá nứt vỡ gợi điều gì?", [
    ("Thời gian trôi qua", "Bạn thấy thời gian trôi qua: vết nứt trên đá là dấu vết của năm tháng.", None),
    ("Sự mong manh của đời người", "Bạn thấy sự mong manh của đời người: đá còn nứt được, huống chi một con người.", None),
    ("Ký ức vẫn còn dù đá đã mòn", "Bạn thấy ký ức vẫn còn: dòng chữ vẫn rõ dù đá đã nứt, như ký ức vẫn ở lại.", None),
    ("Mình chưa chắc", "Chưa chắc cũng không sao: bạn cứ để câu hỏi này mở, nhìn lại vết nứt khi muốn nhé.", None),
 ], fb="Một chi tiết vật chất như vết nứt có thể mang một ý nghĩa rất lớn.", d=q("Q3C.3"),
    **trig("Người dùng nhắc tới cái chết, tưởng niệm, bia mộ", "C5")),
 "Q3C.3": Q("Bạn thử nhìn lại dòng chữ lớn trên đá với cảm giác ấy trong đầu. Dòng chữ gợi cho bạn liên tưởng gì?",
    fb="Mình ghi lại liên tưởng của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6"),
    **trig("Người dùng hỏi dòng chữ nghĩa là gì", "C3")),
 "Q3C.6": Q("Bạn đã nhìn người đàn ông cùng với bờ tường và nền tối quanh ông. Khi nghĩ về mối liên hệ giữa chúng, cảm nhận của bạn về bức tranh có thay đổi không?", [
    ("Bức tranh trở nên buồn hơn", "Bạn thấy bức tranh buồn hơn: bờ tường nứt và nền tối khiến cả bức tranh trầm xuống.", b("BRANCH_3E")),
    ("Bức tranh nhiều ý nghĩa hơn", "Bạn thấy bức tranh nhiều ý nghĩa hơn: khi các phần nối với nhau, nó có thêm một lớp nghĩa.", b("BRANCH_3E")),
    ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững: những gì bạn thấy bằng mắt không cần đổi khi nghĩ thêm.", b("BRANCH_3E")),
    ("Mình muốn nhìn lại bờ tường", "Bạn muốn quay lại bờ tường: mình cùng nhìn lại dòng chữ và vết nứt với những gì vừa nghĩ nhé.", b("BRANCH_2D")),
 ], fb="Nhìn nhân vật cùng không gian quanh họ thường làm bức tranh trọn vẹn hơn."),
}

b3d = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
    ("Người đàn ông trong tranh là ai?", "", q("Q3D.2_A"), {"context": ["C1", "C10"]}),
    ("Ba dòng chữ trên bờ tường viết gì?", "", q("Q3D.2_B"), {"context": ["C3", "C4"]}),
    ("Vì sao bức tranh được vẽ?", "", q("Q3D.2_C"), {"context": ["C5"]}),
    ("Ai đã vẽ bức tranh này?", "", q("Q3D.2_D"), {"context": ["C2"]}),
    ("Chữ trên đá được vẽ thế nào mà trông như khắc?", "", q("Q3D.2_E"), {"context": ["C6"]}),
    ("Vì sao bức tranh này quan trọng?", "", q("Q3D.2_F"), {"context": ["C7", "C11"]}),
    ("Ông mặc trang phục gì?", "", q("Q3D.2_G"), {"context": ["C9"]}),
    ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Khi biết người ta chỉ có thể đoán ông là ai, bạn nhìn gương mặt ấy có khác đi không?", [
    ("Có, ông bí ẩn hơn", "Bạn thấy ông bí ẩn hơn: một người có thật, được vẽ kỹ tới từng nếp da, mà không ai biết chắc tên.", S4),
    ("Có, mình muốn tự đoán nghề của ông", "Bạn muốn tự đoán nghề của ông: cuộn giấy và trang phục là những manh mối trong tay bạn.", S4),
    ("Không, cảm nhận vẫn như trước", "Cảm nhận của bạn vẫn như trước: gương mặt tự nó đã đủ nói, dù không biết tên.", S4),
    ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Không biết tên đôi khi làm mình nhìn một người kỹ hơn."),
 "Q3D.2_B": Q("Biết dòng chữ lớn nghĩa là 'Kỷ niệm trung thành', bạn nhìn lại bờ tường thấy thế nào?", [
    ("Như một lời đề tặng", "Bạn thấy một lời đề tặng: dòng chữ như được viết cho một người, hay về một người.", S4),
    ("Như một lời từ biệt", "Bạn thấy một lời từ biệt: một kỷ niệm khắc trên đá cũng có thể là lời chào cuối.", S4),
    ("Không khác trước", "Cảm nhận của bạn về bờ tường đã rõ từ trước: biết nghĩa của chữ không làm nó đổi đi.", S4),
    ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Biết nghĩa của chữ thường làm cả bức tranh đổi nghĩa theo."),
 "Q3D.2_C": Q("Có giả thuyết bức tranh được vẽ để tưởng nhớ ông sau khi ông mất. Nếu đúng vậy, chi tiết nào trong tranh có ý nghĩa mới với bạn?", [
    ("Bờ tường nứt vỡ", "Bạn thấy bờ tường nứt mang nghĩa mới: nó giống một tấm bia đã qua năm tháng.", S4),
    ("Ánh mắt nhìn xa", "Bạn thấy ánh mắt mang nghĩa mới: nhìn ra ngoài khung tranh như nhìn về một nơi khác.", S4),
    ("Nền tối", "Bạn thấy nền tối mang nghĩa mới: nó có thêm vẻ tĩnh lặng của sự tưởng nhớ.", S4),
    ("Mình muốn nhìn lại bờ tường", "Bạn muốn nhìn lại bờ tường: mình cùng quay về dòng chữ và vết nứt trên đá nhé.", b("BRANCH_2D")),
 ], fb="Một giả thuyết có thể làm mình nhìn lại cả những chi tiết đã quen."),
 "Q3D.2_D": Q("Một họa sĩ của triều đình lại vẽ một người có vẻ ngoài rất bình thường. Điều đó khiến bạn nghĩ gì về người đàn ông?", [
    ("Ông hẳn có vị trí quan trọng", "Bạn nghĩ ông có vị trí quan trọng: được họa sĩ triều đình vẽ thường là dấu hiệu của điều ấy.", S4),
    ("Ông là người được quý trọng", "Bạn nghĩ ông được quý trọng: có thể ông được ai đó rất quý mến nên mới được vẽ lại.", S4),
    ("Mình muốn biết ông là ai", "Bạn muốn biết ông là ai: mình cùng xem những giả thuyết về ông nhé.", q("Q3D.1")),
    ("Không nghĩ gì đặc biệt", "Với bạn, gương mặt quan trọng hơn câu chuyện phía sau: ông là ai cũng không đổi điều bạn thấy.", S4),
 ], fb="Biết ai vẽ đôi khi giúp mình đoán người được vẽ là ai."),
 "Q3D.2_E": Q("Đọc về một kỹ thuật là một chuyện, tự mình nhìn thấy nó lại là chuyện khác. Bạn có muốn quay lại bờ tường để tìm dấu vết của kỹ thuật ấy không?", [
    ("Có", "Bạn muốn tự tìm dấu vết: mình cùng quay về bờ tường, nhìn mép những nét chữ nhé.", b("BRANCH_2D")),
    ("Không, mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
    ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Thấy tận mắt một kỹ thuật làm mình nhớ nó lâu hơn."),
 "Q3D.2_F": Q("Mình muốn nghe suy nghĩ của riêng bạn. Theo bạn, một bức chân dung vẽ một người bình thường có thể quan trọng vì điều gì?", [
    ("Vì nó chân thật", "Bạn nghĩ vì sự chân thật: một gương mặt không tô vẽ giữ lại con người như họ vốn là.", None),
    ("Vì nó giữ lại một con người có thật", "Bạn nghĩ vì nó giữ lại một con người có thật: qua gần sáu thế kỷ, ông vẫn đứng đó.", None),
    ("Vì cách vẽ tài tình", "Bạn nghĩ vì cách vẽ: chữ vẽ mà như khắc, đôi mắt có ánh ướt, những điều ấy giữ người xem lại.", None),
    ("Mình chưa chắc", "Chưa chắc cũng không sao: câu hỏi này còn mở, mỗi người xem có một lý do riêng.", None),
 ], fb="Điều làm một bức tranh quan trọng với bạn có thể khác với sách vở.", d=q("Q3D.3_F")),
 "Q3D.3_F": Q("Mình thử hỏi rộng hơn một chút nhé. Theo bạn, một bức tranh có cần nổi tiếng thì mới đáng để nhìn chậm không?", [
    ("Có", "Bạn nghĩ có: với bạn, sự nổi tiếng là một lý do tốt để dừng lại trước một bức tranh.", None),
    ("Không", "Bạn nghĩ không: với bạn, bức tranh nào cũng có thể đáng nhìn chậm, kể cả bức không ai biết.", None),
    ("Tùy người xem", "Bạn nghĩ tùy người xem: mỗi người có một lý do riêng để dừng lại trước một bức tranh.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=S4),
 "Q3D.2_G": Q("Bạn thử nhìn lại chiếc khăn và chiếc áo với thông tin vừa đọc nhé. Trang phục ấy có giúp bạn hình dung rõ hơn về thời của ông không?", [
    ("Có", "Bạn thấy trang phục giúp mình hình dung: chiếc khăn, chiếc áo là một cửa sổ nhỏ nhìn vào thời của ông.", S4),
    ("Không", "Với bạn, trang phục vẫn chỉ là một phần của bức tranh: gương mặt mới là điều chính.", S4),
    ("Mình muốn nhìn lại trang phục", "Bạn muốn nhìn lại trang phục: mình cùng quay về chiếc khăn xanh và chiếc áo đỏ nhé.", b("BRANCH_2B")),
 ], fb="Biết thêm về trang phục giúp mình nhìn nó bằng con mắt khác."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
    fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

b3e = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
    ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một chi tiết khác trong tranh để bắt đầu nhìn lại nhé.", q("Q3E.2_A")),
    ("Không, mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại: nó đã dựa vào những chi tiết bạn tự tìm thấy trên bức tranh.", S4),
    ("Mình muốn kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra lại: mình cùng xem cách hiểu ấy dựa vào những chi tiết nào trên tranh nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một chi tiết khác. Bạn muốn thử nhìn lại bức tranh từ chi tiết nào?", [
    ("Từ dòng chữ thay vì gương mặt", "Bạn bắt đầu từ dòng chữ: nhìn từ đó, bức tranh giống một tấm bia hơn là một chân dung.", None),
    ("Từ cuộn giấy", "Bạn bắt đầu từ cuộn giấy: nhìn từ đó, ông trở thành một người của công việc và giấy tờ.", None),
    ("Từ vết nứt trên đá", "Bạn bắt đầu từ vết nứt: nhìn từ đó, bức tranh như đang nói về thời gian.", None),
    ("Từ nền tối", "Bạn bắt đầu từ nền tối: nhìn từ đó, ông trông cô độc hơn giữa khoảng đen.", None),
 ], fb="Đổi điểm bắt đầu thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh theo một cách mới. Khi nhìn như vậy, cảm nhận của bạn về người đàn ông có thay đổi không?", [
    ("Có, khác hẳn", "Bạn thấy khác hẳn: chỉ cần đổi điểm bắt đầu, cả bức tranh đã mang một câu chuyện khác.", None),
    ("Có, một chút", "Bạn thấy khác một chút: một thay đổi nhỏ cũng cho thấy bạn đã thật sự nhìn lại bức tranh.", None),
    ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác: nó đã có những chi tiết trên tranh làm điểm tựa.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
    ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh: ánh mắt, dòng chữ, vết nứt là điểm tựa rõ nhất.", None),
    ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi đứng trước gương mặt ấy cũng là một nguồn hiểu rất thật.", None),
    ("Thông tin mình đã đọc", "Bạn dựa vào thông tin đã đọc: những câu chuyện phía sau giúp bạn nhìn rõ hơn những gì có trên tranh.", None),
    ("Kết hợp tất cả", "Bạn kết hợp tất cả: mắt thấy, lòng cảm và điều đã biết cùng dựng nên một cách hiểu vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
    ("Có", "Bạn thấy có chi tiết khiến mình nghĩ khác: mình cùng thử nhìn lại bức tranh từ chi tiết ấy nhé.", q("Q3E.2_A")),
    ("Không", "Cách hiểu của bạn đã đi qua câu hỏi này: chưa có chi tiết nào trên tranh khiến bạn phải đổi ý.", S4),
    ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

# =============================================================================== STAGE 4 (khung chung)
st4 = ms.skeleton(REF, "stage4")
q43b = st4["questions"]["Q4.3_B"]
q43b["options"] = [
    {"id": "A", "label": "Gương mặt và ánh mắt", "feedback": "Bạn nhớ gương mặt: đôi mắt có ánh ướt, nhìn sang một bên, và đôi môi khép chặt."},
    {"id": "B", "label": "Chiếc khăn và trang phục", "feedback": "Bạn nhớ trang phục: khối khăn xanh lục quấn quanh đầu, chiếc áo đỏ viền lông nâu ở cổ."},
    {"id": "C", "label": "Bàn tay và cuộn giấy", "feedback": "Bạn nhớ bàn tay: những ngón tay cầm cuộn giấy nhỏ màu kem, có vài nét chữ ở mặt ngoài."},
    {"id": "D", "label": "Bờ tường đá và dòng chữ", "feedback": "Bạn nhớ bờ tường: ba dòng chữ như khắc vào đá, và vết nứt chạy chéo qua mặt đá."},
    {"id": "E", "label": "Bố cục và ánh sáng", "feedback": "Bạn nhớ cách bức tranh được dựng: một người trên nền tối, ánh sáng từ trái, bờ đá phía dưới."},
]
q43e = st4["questions"]["Q4.3_E"]
q43e["options"] = [
    {"id": "A", "label": "Gương mặt", "next": b("BRANCH_2A"), "feedback": "Mình cùng quay lại gương mặt nhé."},
    {"id": "B", "label": "Chiếc khăn và trang phục", "next": b("BRANCH_2B"), "feedback": "Mình cùng quay lại chiếc khăn và trang phục nhé."},
    {"id": "C", "label": "Bàn tay và cuộn giấy", "next": b("BRANCH_2C"), "feedback": "Mình cùng quay lại bàn tay và cuộn giấy nhé."},
    {"id": "D", "label": "Bờ tường đá và dòng chữ", "next": b("BRANCH_2D"), "feedback": "Mình cùng quay lại bờ tường đá nhé."},
    {"id": "E", "label": "Bố cục và ánh sáng", "next": b("BRANCH_2E"), "feedback": "Mình cùng nhìn lại bố cục và ánh sáng nhé."},
    {"id": "F", "label": "Một chủ đề lịch sử", "next": b("BRANCH_3D"), "feedback": "Mình cùng tìm hiểu câu chuyện phía sau bức tranh nhé."},
]
q43e["max_options_exception"] = True

# =============================================================================== ghép
brief = json.loads((ROOT / "content/paintings/leal-souvenir/brief.json").read_text(encoding="utf-8"))
painting = json.loads((ROOT / "content/paintings/leal-souvenir/painting.json").read_text(encoding="utf-8"))


def br(title, qs, entry, extra=None):
    d = {"title": title, "entry_question": entry, "questions": qs}
    d.update(extra or {})
    return d


blocks = {
    "STAGE_1": {"id": "STAGE_1", "name": "FIRST IMPRESSION", "goal": "Ấn tượng đầu, 1 chi tiết liên quan đến ấn tượng đầu",
                "questions": s1},
    "BRANCH_2A": br("Gương mặt và ánh mắt", b2a, "Q2A.1"),
    "BRANCH_2B": br("Khăn đội đầu và trang phục", b2b, "Q2B.1"),
    "BRANCH_2C": br("Bàn tay và cuộn giấy", b2c, "Q2C.1"),
    "BRANCH_2D": br("Bờ tường đá và dòng chữ", b2d, "Q2D.1"),
    "BRANCH_2E": br("Bố cục, màu sắc và ánh sáng", b2e, "Q2E.1", {"entry_rules": [
        {"condition": "Người dùng vào nhánh từ lựa chọn 'màu sắc/ánh sáng' (entry_hint = color_light) hoặc chọn màu sắc/ánh sáng ở bất kỳ câu hỏi nào",
         "start_at": "Q2E.3"},
        {"condition": "Các trường hợp còn lại", "start_at": "Q2E.1"}]}),
    "cross": [{**g, "input_type": "free_text_or_options",
               "next_after_answer": {"type": "dynamic", "rule": "return_current_branch"}} for g in cross],
    "BRANCH_3A": br("Phân tích cảm xúc", b3a, "Q3A.1"),
    "BRANCH_3B": br("Liên hệ bản thân", b3b, "Q3B.1"),
    "BRANCH_3C": br("Ý nghĩa của bờ tường và nền tối", b3c, "Q3C.1"),
    "BRANCH_3D": br("Kiến thức hội họa và bối cảnh lịch sử", b3d, "Q3D.1"),
    "BRANCH_3E": br("Tìm hiểu, cân nhắc góc nhìn khác", b3e, "Q3E.1"),
    "STAGE_4": st4,
}
script = ms.assemble("leal-souvenir", painting, brief, blocks, REF)
script["meta"]["generated_by"] = "Claude, viết tay theo luồng Mona_Lisa / Landscape_with_St_Jerome"
out = ROOT / "content/paintings/leal-souvenir/script.json"
if out.exists():                                   # dựng lại thì giữ trạng thái duyệt và khối meta.artwork
    _old = json.loads(out.read_text(encoding="utf-8")).get("meta") or {}
    script["meta"].update({k: _old[k] for k in ("status", "reviewed") if k in _old})
    if _old.get("artwork"):
        sys.path.insert(0, str(ROOT))
        from Chatbot.sync_artwork import _with_artwork
        script["meta"] = _with_artwork(script["meta"], _old["artwork"])
out.write_text(json.dumps(script, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("đã ghi", out)
