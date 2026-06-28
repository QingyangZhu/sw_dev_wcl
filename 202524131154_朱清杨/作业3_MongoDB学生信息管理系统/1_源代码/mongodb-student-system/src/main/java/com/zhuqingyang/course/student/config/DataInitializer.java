package com.zhuqingyang.course.student.config;

import com.zhuqingyang.course.student.model.Student;
import com.zhuqingyang.course.student.repository.StudentRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import java.time.LocalDate;
import java.util.List;

@Component
public class DataInitializer implements CommandLineRunner {
    private final StudentRepository repository;

    public DataInitializer(StudentRepository repository) {
        this.repository = repository;
    }

    @Override
    public void run(String... args) {
        if (repository.count() > 0) {
            return;
        }
        repository.saveAll(List.of(
                new Student("202524131154", "朱清杨", "25级软件工程1班", "多Agent软件开发", 36,
                        "zhuqingyang@example.com", "13800000001", "王成良", "分布式多Agent科研协同平台", LocalDate.of(2025, 9, 1), "在读"),
                new Student("202524131155", "李文博", "25级软件工程1班", "RAG知识库系统", 32,
                        "liwenbo@example.com", "13800000002", "王成良", "科研文献知识库构建", LocalDate.of(2025, 9, 1), "在读"),
                new Student("202524131156", "陈思雨", "25级软件工程1班", "语音查询与NLP", 28,
                        "chensiyu@example.com", "13800000003", "王成良", "通用语音查询系统", LocalDate.of(2025, 9, 1), "在读"),
                new Student("202524131157", "周航", "25级软件工程1班", "MongoDB数据应用", 30,
                        "zhouhang@example.com", "13800000004", "王成良", "学生科研档案管理", LocalDate.of(2025, 9, 1), "在读")
        ));
    }
}
