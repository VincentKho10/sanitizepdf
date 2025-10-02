import fitz
import os

output="result"

def sanitize(path, output_file):
    try:
        new_doc = fitz.open()
        inp_doc = fitz.open(path)
        
        for page in inp_doc:
            pno = page.number
            ph = page.rect.height
            pw = page.rect.width
            
            new_page = new_doc._newPage(pno=pno, width=pw, height=ph)
            
            pix = page.get_pixmap(dpi=150)
            new_page.insert_image(new_page.rect,pixmap=pix)
        if(os.path.exists(output_file)):
            os.remove(output_file)
        new_doc.save(output_file, garbage=4, deflate=True, clean=True)
        
        inp_doc.close()
        new_doc.close()
        print('Converting Done')
        return
    except RuntimeError as err:
        print(err)

def main():
    try:
        running = True
        mode = 0
        while(running):
            print("PdfPure Only Image and Pdf")
            print("Options:")
            print("1. Single File")
            print("2. Multiple File")
            print("0. to exit")
            mode = input("Insert Your Sanitize Mode (number e.g[1]):")
            if(mode=="1"):
                print(mode)
                input_path = input("input your file name (without ext e.g [.pdf]):")
                path = '{file}{ext}'.format(file=input_path, ext=".pdf")
                output_file = "sanitized_{filename}".format(filename = path)
                sanitize(input_path, output_file)
            elif(mode=="2"):
                input_path = input("input your folder to be converted name (name e.g: [input]):") or "input"
                output_path = input("input your folder converted to name (name e.g: [output]):") or "output"
                
                if(not os.path.exists(input_path)):
                    os.mkdir(input_path)
                if(not os.path.exists(output_path)):
                    os.mkdir(output_path)
                    os.chmod(output_path, 0o777)
                
                files = [os.path.join(input_path,v) for v in os.listdir(input_path) if v.lower().endswith(".pdf")]
                
                for f in files:
                    dirname, fname = f.split('\\')
                    output_file = "sanitized_{filename}".format(filename = fname)
                    sanitize(f, '{opath}/{ofile}'.format(opath=output_path, ofile=output_file))
                return
                
            elif(mode=="0"):
                running = False
            else:
                print("Feature Not Yet Added")
        return
    except RuntimeError as err:
        print(err)

if __name__ == "__main__":
    main()